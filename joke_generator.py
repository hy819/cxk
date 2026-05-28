import requests
import json
from typing import Dict, List, Optional
import time

class JokeGenerator:
    """Random joke generator using external APIs"""
    
    def __init__(self):
        """Initialize the joke generator with available API endpoints"""
        self.apis = {
            'official': 'https://official-joke-api.appspot.com',
            'jokeapi': 'https://v2.jokeapi.dev',
            'local': 'https://api.github.com'  # Fallback
        }
        self.timeout = 5  # seconds
    
    def get_random_joke_official(self) -> Optional[Dict]:
        """
        Get a random joke from Official Joke API
        
        Returns:
            Dictionary containing joke data or None if failed
        """
        try:
            print("Fetching joke from Official Joke API...")
            url = f"{self.apis['official']}/random_joke"
            
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()
            
            data = response.json()
            
            return {
                'source': 'Official Joke API',
                'type': 'single',
                'joke': data.get('setup', '') + ' ' + data.get('punchline', ''),
                'setup': data.get('setup'),
                'punchline': data.get('punchline'),
                'id': data.get('id')
            }
        except requests.exceptions.RequestException as e:
            print(f"Error fetching from Official Joke API: {e}")
            return None
    
    def get_random_joke_jokeapi(self, category: str = 'any') -> Optional[Dict]:
        """
        Get a random joke from JokeAPI
        Supports multiple categories: general, programming, knock-knock, etc.
        
        Args:
            category: Joke category (default: 'any')
        
        Returns:
            Dictionary containing joke data or None if failed
        """
        try:
            print(f"Fetching joke from JokeAPI (Category: {category})...")
            url = f"{self.apis['jokeapi']}/joke/{category}"
            
            params = {
                'format': 'json',
                'type': 'single'  # Get single-part jokes
            }
            
            response = requests.get(url, params=params, timeout=self.timeout)
            response.raise_for_status()
            
            data = response.json()
            
            if data.get('error'):
                print(f"API Error: {data.get('message')}")
                return None
            
            return {
                'source': 'JokeAPI',
                'type': data.get('type'),
                'category': data.get('category'),
                'joke': data.get('joke'),
                'setup': data.get('setup'),
                'delivery': data.get('delivery'),
                'id': data.get('id')
            }
        except requests.exceptions.RequestException as e:
            print(f"Error fetching from JokeAPI: {e}")
            return None
    
    def get_joke_categories(self) -> Optional[List[str]]:
        """
        Get available joke categories from JokeAPI
        
        Returns:
            List of available categories or None if failed
        """
        try:
            print("Fetching joke categories...")
            url = f"{self.apis['jokeapi']}/info"
            
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()
            
            data = response.json()
            categories = data.get('categories', [])
            
            return categories
        except requests.exceptions.RequestException as e:
            print(f"Error fetching categories: {e}")
            return None
    
    def get_random_joke(self, api: str = 'official', category: str = 'any') -> Optional[Dict]:
        """
        Get a random joke from specified API
        
        Args:
            api: API to use ('official' or 'jokeapi')
            category: Joke category (for jokeapi)
        
        Returns:
            Dictionary containing joke data or None if failed
        """
        if api.lower() == 'official':
            return self.get_random_joke_official()
        elif api.lower() == 'jokeapi':
            return self.get_random_joke_jokeapi(category)
        else:
            print(f"Unknown API: {api}")
            return None
    
    def display_joke(self, joke_data: Dict) -> None:
        """
        Display joke in a formatted way
        
        Args:
            joke_data: Dictionary containing joke information
        """
        if not joke_data:
            print("No joke data to display")
            return
        
        print("\n" + "="*60)
        print(f"Source: {joke_data.get('source')}")
        print(f"Category: {joke_data.get('category', 'N/A')}")
        print("="*60)
        
        if joke_data.get('type') == 'twopart':
            print(f"\n📝 Setup: {joke_data.get('setup')}")
            print(f"😄 Delivery: {joke_data.get('delivery')}")
        else:
            print(f"\n😄 {joke_data.get('joke')}")
        
        print("="*60 + "\n")
    
    def get_multiple_jokes(self, count: int = 5, api: str = 'official', 
                          delay: float = 0.5) -> List[Dict]:
        """
        Get multiple jokes with delay to avoid rate limiting
        
        Args:
            count: Number of jokes to fetch
            api: API to use
            delay: Delay between requests in seconds
        
        Returns:
            List of joke dictionaries
        """
        jokes = []
        
        print(f"Fetching {count} jokes...")
        for i in range(count):
            joke = self.get_random_joke(api)
            if joke:
                jokes.append(joke)
                print(f"✓ Joke {i+1}/{count} fetched")
            
            if i < count - 1:
                time.sleep(delay)
        
        return jokes
    
    def save_jokes_to_file(self, jokes: List[Dict], filename: str = 'jokes.json') -> bool:
        """
        Save jokes to a JSON file
        
        Args:
            jokes: List of joke dictionaries
            filename: Output filename
        
        Returns:
            True if successful, False otherwise
        """
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(jokes, f, indent=2, ensure_ascii=False)
            
            print(f"✓ Saved {len(jokes)} jokes to {filename}")
            return True
        except Exception as e:
            print(f"Error saving jokes: {e}")
            return False
    
    def load_jokes_from_file(self, filename: str = 'jokes.json') -> List[Dict]:
        """
        Load jokes from a JSON file
        
        Args:
            filename: Input filename
        
        Returns:
            List of joke dictionaries
        """
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                jokes = json.load(f)
            
            print(f"✓ Loaded {len(jokes)} jokes from {filename}")
            return jokes
        except Exception as e:
            print(f"Error loading jokes: {e}")
            return []


def main():
    """Main function - Usage examples"""
    
    generator = JokeGenerator()
    
    print("\n" + "="*60)
    print("🎭 RANDOM JOKE GENERATOR 🎭")
    print("="*60 + "\n")
    
    # Example 1: Get a single random joke
    print("Example 1: Get a random joke from Official Joke API")
    print("-" * 60)
    joke = generator.get_random_joke('official')
    generator.display_joke(joke)
    
    # Example 2: Get a joke from specific category
    print("Example 2: Get a programming joke from JokeAPI")
    print("-" * 60)
    joke = generator.get_random_joke('jokeapi', category='programming')
    generator.display_joke(joke)
    
    # Example 3: Get available categories
    print("Example 3: Available joke categories")
    print("-" * 60)
    categories = generator.get_joke_categories()
    if categories:
        print(f"Available categories: {', '.join(categories)}\n")
    
    # Example 4: Get multiple jokes
    print("Example 4: Get 3 random jokes")
    print("-" * 60)
    jokes = generator.get_multiple_jokes(count=3, api='official', delay=1)
    for i, joke in enumerate(jokes, 1):
        print(f"\nJoke {i}:")
        generator.display_joke(joke)
    
    # Example 5: Save jokes to file
    if jokes:
        generator.save_jokes_to_file(jokes)
    
    # Example 6: Load jokes from file
    loaded_jokes = generator.load_jokes_from_file()
    if loaded_jokes:
        print(f"First loaded joke:")
        generator.display_joke(loaded_jokes[0])


if __name__ == '__main__':
    main()
