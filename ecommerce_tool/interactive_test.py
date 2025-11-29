# interactive_test.py
import os
import sys
from colorama import Fore, Style, init
from config.config_manager import ConfigManager
from config.credential_manager import CredentialManager
from integrations.etsy_integration import EtsyIntegration
from integrations.woocommerce_integration import WooCommerceIntegration
from integrations.ebay_integration import EbayIntegration

init(autoreset=True)

class InteractiveTester:
    def __init__(self):
        self.config_manager = ConfigManager()
        self.credential_manager = CredentialManager()
        self.integrations = {
            'etsy': EtsyIntegration(self.config_manager, self.credential_manager),
            'woocommerce': WooCommerceIntegration(self.config_manager, self.credential_manager),
            'ebay': EbayIntegration(self.config_manager, self.credential_manager),
        }
    
    def print_header(self, title):
        print(f"\n{Fore.CYAN}{'='*50}")
        print(f"{title}")
        print(f"{'='*50}{Style.RESET_ALL}")
    
    def test_single_platform(self, platform_name):
        self.print_header(f"Testing {platform_name.upper()}")
        
        integration = self.integrations.get(platform_name)
        if not integration:
            print(f"{Fore.RED}Integration not found for {platform_name}")
            return
        
        # Check if enabled
        if not self.config_manager.get_platform_status(platform_name):
            print(f"{Fore.YELLOW}Platform is disabled in configuration")
            enable = input(f"Enable {platform_name}? (y/n): ").lower().strip()
            if enable == 'y':
                self.config_manager.set_platform_status(platform_name, True)
                print(f"{Fore.GREEN}Platform enabled")
        
        # Check credentials
        credentials = self.credential_manager.get_platform_credentials(platform_name)
        if not credentials:
            print(f"{Fore.RED}No credentials found for {platform_name}")
            print(f"{Fore.YELLOW}Please configure credentials first")
            return
        
        print(f"{Fore.GREEN}Found credentials: {list(credentials.keys())}")
        
        # Test days back
        try:
            days_back = int(input("Days back to fetch (default 1): ") or "1")
        except ValueError:
            days_back = 1
        
        # Run test
        print(f"{Fore.YELLOW}Fetching orders from last {days_back} day(s)...")
        try:
            orders = integration.fetch_and_process(days_back)
            
            if orders:
                print(f"{Fore.GREEN}✅ Success! Found {len(orders)} orders")
                print(f"\n{Fore.CYAN}First order sample:{Style.RESET_ALL}")
                for key, value in list(orders[0].items())[:5]:  # Show first 5 fields
                    print(f"  {key}: {value}")
            else:
                print(f"{Fore.YELLOW}⚠️  No orders found (this might be normal if no new orders)")
                
        except Exception as e:
            print(f"{Fore.RED}❌ Error: {e}")
            import traceback
            traceback.print_exc()
    
    def show_menu(self):
        while True:
            self.print_header("E-COMMERCE INTEGRATION TESTER")
            
            print("Select platform to test:")
            print(f"{Fore.CYAN}1. Etsy")
            print(f"{Fore.CYAN}2. WooCommerce") 
            print(f"{Fore.CYAN}3. eBay")
            print(f"{Fore.CYAN}4. Test All Platforms")
            print(f"{Fore.RED}5. Exit{Style.RESET_ALL}")
            
            choice = input(f"\n{Fore.GREEN}Enter your choice (1-5): {Style.RESET_ALL}")
            
            if choice == '1':
                self.test_single_platform('etsy')
            elif choice == '2':
                self.test_single_platform('woocommerce')
            elif choice == '3':
                self.test_single_platform('ebay')
            elif choice == '4':
                for platform in ['etsy', 'woocommerce', 'ebay']:
                    self.test_single_platform(platform)
            elif choice == '5':
                print(f"{Fore.GREEN}Goodbye!")
                break
            else:
                print(f"{Fore.RED}Invalid choice!")
            
            input(f"\n{Fore.YELLOW}Press Enter to continue...")

if __name__ == "__main__":
    tester = InteractiveTester()
    tester.show_menu()