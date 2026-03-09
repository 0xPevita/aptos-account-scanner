#!/usr/bin/env python3
import argparse
import requests

APTOS_API = "https://api.testnet.aptoslabs.com/v1"
SHELBY_API = "https://api.shelbynet.shelby.xyz/shelby/v1"


def get_apt_balance(address):
    url = f"{APTOS_API}/accounts/{address}/resource/0x1::coin::CoinStore%3C0x1::aptos_coin::AptosCoin%3E"
    r = requests.get(url)
    if r.status_code == 200:
        return int(r.json().get("data", {}).get("coin", {}).get("value", 0)) / 1e8
    return 0.0


def get_tx_count(address):
    r = requests.get(f"{APTOS_API}/accounts/{address}")
    return r.json().get("sequence_number", "0") if r.status_code == 200 else "0"


def get_blobs(address):
    try:
        r = requests.get(f"{SHELBY_API}/blobs/{address}", timeout=10)
        return r.json().get("blobs", []) if r.status_code == 200 else []
    except Exception:
        return []


def scan(address, verbose=False):
    print(f"\n🔍 Scanning: {address[:20]}...")
    balance = get_apt_balance(address)
    tx_count = get_tx_count(address)
    blobs = get_blobs(address)
    print(f"  💰 Balance: {balance:.4f} APT")
    print(f"  📦 Blobs: {len(blobs)}")
    print(f"  🔢 Txs: {tx_count}")
    if verbose and blobs:
        for b in blobs[:10]:
            print(f"     {b.get('blob_name', 'unknown')}")
        if len(blobs) > 10:
            print(f"     ... and {len(blobs)-10} more")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("addresses", nargs="+")
    p.add_argument("--verbose", "-v", action="store_true")
    args = p.parse_args()
    print("🔭 Aptos Account Scanner — Shelby Protocol")
    print("=" * 50)
    for addr in args.addresses:
        scan(addr, args.verbose)
