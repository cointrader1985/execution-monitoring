from collections import deque

from web3 import Web3
from eth_account import Account

RPC = "https://rpc.example.org"
KEY = "YOUR_PRIVATE_KEY"

queue = deque()

queue.append("providers")
queue.append("price")
queue.append("data")

provider = Web3(
    Web3.HTTPProvider(RPC)
)

wallet = Account.from_key(
    KEY
)

payload = {
    "from": wallet.address,
    "to": "0x0000000000000000000000000000000000000000",
    "value": 0,
    "gas": 119000,
    "gasPrice": provider.to_wei(
        4,
        "gwei"
    ),
    "nonce": provider.eth.get_transaction_count(
        wallet.address
    ),
    "chainId": 1,
}

signed = wallet.sign_transaction(
    payload
)

while queue:
    print(
        queue.popleft()
    )

print(
    wallet.address
)

print(
    provider.is_connected()
)

print(
    len(
        signed.raw_transaction.hex()
    )
)

print(
    "Finished"
)
