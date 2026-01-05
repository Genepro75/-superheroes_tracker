import requests
import json

BASE_URL = 'http://localhost:5000'

def test_endpoints():
    print("Testing API endpoints...")
    
    # Test GET /heroes
    print("\n1. Testing GET /heroes")
    response = requests.get(f'{BASE_URL}/heroes')
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        heroes = response.json()
        print(f"Found {len(heroes)} heroes")
        print(f"First hero: {heroes[0] if heroes else 'None'}")
    
    # Test GET /heroes/1
    print("\n2. Testing GET /heroes/1")
    response = requests.get(f'{BASE_URL}/heroes/1')
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        hero = response.json()
        print(f"Hero: {hero['name']} ({hero['super_name']})")
        print(f"Powers: {len(hero.get('hero_powers', []))}")
    
    # Test GET /powers
    print("\n3. Testing GET /powers")
    response = requests.get(f'{BASE_URL}/powers')
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        powers = response.json()
        print(f"Found {len(powers)} powers")
    
    # Test POST /hero_powers
    print("\n4. Testing POST /hero_powers")
    data = {
        "strength": "Average",
        "power_id": 1,
        "hero_id": 3
    }
    response = requests.post(f'{BASE_URL}/hero_powers', json=data)
    print(f"Status: {response.status_code}")
    if response.status_code == 201:
        hero_power = response.json()
        print(f"Created hero power: {hero_power['hero']['name']} - {hero_power['power']['name']}")

if __name__ == '__main__':
    try:
        test_endpoints()
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to the API. Make sure the Flask app is running on localhost:5000")