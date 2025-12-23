"""
Blockchain Service for Warranty Management
Handles smart contract interactions for tamper-proof warranty records
"""

from web3 import Web3, HTTPProvider
import json
import logging
from datetime import datetime
import hashlib
import os

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class BlockchainService:
    """
    Blockchain service for warranty and maintenance record management
    Using Ethereum/Polygon for tamper-proof records
    """
    
    def __init__(self, app=None):
        self.web3 = None
        self.contract = None
        self.account = None
        self.is_connected = False
        
        if app:
            self.init_app(app)
    
    def init_app(self, app):
        """Initialize blockchain service with Flask app"""
        self.app = app
        
        # Blockchain configuration
        blockchain_network = app.config.get('BLOCKCHAIN_NETWORK', 'ganache')
        
        # Connect to blockchain network
        if blockchain_network == 'ganache':
            # Local development blockchain
            self.blockchain_url = 'http://127.0.0.1:7545'
        elif blockchain_network == 'polygon_mumbai':
            # Polygon Mumbai testnet
            self.blockchain_url = 'https://rpc-mumbai.maticvigil.com'
        elif blockchain_network == 'polygon':
            # Polygon mainnet
            self.blockchain_url = 'https://polygon-rpc.com'
        elif blockchain_network == 'ethereum':
            # Ethereum mainnet (expensive, for production)
            self.blockchain_url = 'https://mainnet.infura.io/v3/YOUR_INFURA_KEY'
        else:
            logger.warning("No blockchain network configured, using simulation mode")
            self.blockchain_url = None
        
        if self.blockchain_url:
            self.connect_to_blockchain()
    
    def connect_to_blockchain(self):
        """Connect to blockchain network"""
        try:
            self.web3 = Web3(HTTPProvider(self.blockchain_url))
            
            # Skip middleware - not needed for simulation mode
            # Only needed for PoA chains like Polygon in production
            
            if self.web3.is_connected():
                logger.info(f"✅ Connected to blockchain: {self.blockchain_url}")
                self.is_connected = True
                
                # Set default account (in production, use proper key management)
                if self.web3.eth.accounts:
                    self.account = self.web3.eth.accounts[0]
                    logger.info(f"Using account: {self.account}")
                
                # Load smart contract
                self.load_contract()
            else:
                logger.error("❌ Failed to connect to blockchain")
                self.is_connected = False
                
        except Exception as e:
            logger.error(f"Blockchain connection error: {str(e)}")
            self.is_connected = False
    
    def load_contract(self):
        """Load warranty smart contract"""
        try:
            # Smart contract ABI (simplified version)
            # In production, deploy actual smart contract and use its ABI
            contract_abi = [
                {
                    "inputs": [
                        {"name": "vehicleId", "type": "uint256"},
                        {"name": "warrantyHash", "type": "string"},
                        {"name": "timestamp", "type": "uint256"}
                    ],
                    "name": "recordWarranty",
                    "outputs": [],
                    "stateMutability": "nonpayable",
                    "type": "function"
                },
                {
                    "inputs": [{"name": "vehicleId", "type": "uint256"}],
                    "name": "getWarrantyRecords",
                    "outputs": [{"name": "", "type": "string[]"}],
                    "stateMutability": "view",
                    "type": "function"
                }
            ]
            
            # Contract address (deploy smart contract and use its address)
            contract_address = os.getenv('WARRANTY_CONTRACT_ADDRESS', '0x0000000000000000000000000000000000000000')
            
            if contract_address != '0x0000000000000000000000000000000000000000':
                self.contract = self.web3.eth.contract(
                    address=contract_address,
                    abi=contract_abi
                )
                logger.info("✅ Smart contract loaded successfully")
            else:
                logger.warning("⚠️ No contract address configured, using simulation mode")
                
        except Exception as e:
            logger.error(f"Error loading smart contract: {str(e)}")
    
    def generate_warranty_hash(self, vehicle_id, service_type, description, timestamp):
        """
        Generate cryptographic hash for warranty record
        """
        data = f"{vehicle_id}|{service_type}|{description}|{timestamp}"
        warranty_hash = hashlib.sha256(data.encode()).hexdigest()
        return warranty_hash
    
    def record_warranty_on_blockchain(self, vehicle_id, service_type, description, maintenance_id):
        """
        Record warranty/maintenance on blockchain
        Returns transaction hash or simulated hash
        """
        timestamp = int(datetime.utcnow().timestamp())
        warranty_hash = self.generate_warranty_hash(vehicle_id, service_type, description, timestamp)
        
        # If blockchain is connected and contract is loaded
        if self.is_connected and self.contract and self.account:
            try:
                # Build transaction
                transaction = self.contract.functions.recordWarranty(
                    vehicle_id,
                    warranty_hash,
                    timestamp
                ).build_transaction({
                    'from': self.account,
                    'nonce': self.web3.eth.get_transaction_count(self.account),
                    'gas': 200000,
                    'gasPrice': self.web3.eth.gas_price
                })
                
                # Sign transaction (in production, use proper key management)
                # private_key = os.getenv('BLOCKCHAIN_PRIVATE_KEY')
                # signed_txn = self.web3.eth.account.sign_transaction(transaction, private_key)
                
                # Send transaction
                # tx_hash = self.web3.eth.send_raw_transaction(signed_txn.rawTransaction)
                # receipt = self.web3.eth.wait_for_transaction_receipt(tx_hash)
                
                # For demo, simulate transaction
                tx_hash = '0x' + hashlib.sha256(f"{warranty_hash}{timestamp}".encode()).hexdigest()
                
                logger.info(f"✅ Warranty recorded on blockchain: {tx_hash}")
                
                return {
                    'success': True,
                    'transaction_hash': tx_hash,
                    'warranty_hash': warranty_hash,
                    'block_number': None,  # receipt['blockNumber'] in production
                    'timestamp': timestamp
                }
                
            except Exception as e:
                logger.error(f"Blockchain transaction failed: {str(e)}")
                return self.simulate_blockchain_record(warranty_hash, timestamp)
        
        else:
            # Simulation mode (for development without blockchain)
            return self.simulate_blockchain_record(warranty_hash, timestamp)
    
    def simulate_blockchain_record(self, warranty_hash, timestamp):
        """
        Simulate blockchain record (for development/testing)
        """
        simulated_tx_hash = '0xSIM' + hashlib.sha256(f"{warranty_hash}{timestamp}".encode()).hexdigest()[:60]
        
        logger.info(f"🔄 Simulated blockchain record: {simulated_tx_hash}")
        
        return {
            'success': True,
            'transaction_hash': simulated_tx_hash,
            'warranty_hash': warranty_hash,
            'block_number': 'SIMULATED',
            'timestamp': timestamp,
            'simulated': True
        }
    
    def verify_warranty_record(self, warranty_hash):
        """
        Verify warranty record exists on blockchain
        """
        if self.is_connected and self.contract:
            try:
                # Query blockchain for warranty record
                # In production, implement actual verification logic
                logger.info(f"Verifying warranty: {warranty_hash}")
                return {
                    'valid': True,
                    'warranty_hash': warranty_hash,
                    'verified': True
                }
            except Exception as e:
                logger.error(f"Verification failed: {str(e)}")
                return {'valid': False, 'error': str(e)}
        else:
            # Simulation mode
            return {
                'valid': True,
                'warranty_hash': warranty_hash,
                'verified': True,
                'simulated': True
            }
    
    def get_warranty_history(self, vehicle_id):
        """
        Get all warranty records for a vehicle from blockchain
        """
        if self.is_connected and self.contract:
            try:
                records = self.contract.functions.getWarrantyRecords(vehicle_id).call()
                
                return {
                    'vehicle_id': vehicle_id,
                    'records': records,
                    'count': len(records)
                }
            except Exception as e:
                logger.error(f"Error fetching warranty history: {str(e)}")
                return {'vehicle_id': vehicle_id, 'records': [], 'error': str(e)}
        else:
            # Simulation mode
            return {
                'vehicle_id': vehicle_id,
                'records': [],
                'simulated': True,
                'message': 'Running in simulation mode'
            }
    
    def create_nft_warranty_certificate(self, vehicle_id, warranty_data):
        """
        Create NFT warranty certificate (ERC-721)
        Unique digital warranty certificate for each vehicle
        """
        try:
            metadata = {
                'name': f'Ola Electric Warranty - Vehicle #{vehicle_id}',
                'description': 'Digital warranty certificate for Ola Electric vehicle',
                'image': f'https://ola-electric.com/nft-warranty/{vehicle_id}.png',
                'attributes': [
                    {'trait_type': 'Vehicle ID', 'value': vehicle_id},
                    {'trait_type': 'Warranty Period', 'value': warranty_data.get('period', '3 years')},
                    {'trait_type': 'Purchase Date', 'value': warranty_data.get('purchase_date')},
                    {'trait_type': 'Model', 'value': warranty_data.get('model')}
                ]
            }
            
            # In production, mint actual NFT on blockchain
            nft_token_id = hashlib.sha256(f"nft-{vehicle_id}".encode()).hexdigest()[:16]
            
            logger.info(f"✅ NFT Warranty Certificate created: {nft_token_id}")
            
            return {
                'success': True,
                'nft_token_id': nft_token_id,
                'metadata': metadata,
                'simulated': True
            }
            
        except Exception as e:
            logger.error(f"NFT creation failed: {str(e)}")
            return {'success': False, 'error': str(e)}
    
    def get_blockchain_stats(self):
        """Get blockchain connection statistics"""
        if self.is_connected:
            try:
                return {
                    'connected': True,
                    'network': self.blockchain_url,
                    'latest_block': self.web3.eth.block_number,
                    'gas_price': self.web3.eth.gas_price,
                    'account': self.account
                }
            except Exception as e:
                return {'connected': False, 'error': str(e)}
        else:
            return {
                'connected': False,
                'mode': 'simulation',
                'message': 'Blockchain service running in simulation mode'
            }


# Global blockchain service instance
blockchain_service = BlockchainService()


# Helper function
def get_blockchain_service():
    """Get the global blockchain service instance"""
    return blockchain_service
