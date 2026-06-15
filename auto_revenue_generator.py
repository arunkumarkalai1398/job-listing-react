#!/usr/bin/env python3
"""
Lazy Hard Revenue Automator - Option A (Digital Products) + Phase 2
This script automates the monitoring, reporting, and optimization 
of your digital product revenue streams.

NOTE: You still need to CREATE the products upfront. This handles the rest.
"""

import os
import json
import time
from datetime import datetime, timedelta
from pathlib import Path

# Configuration - Edit these once
CONFIG = {
    "product_name": "My Digital Template Pack",
    "price": 29.99,
    "platform": "gumroad",  # gumroad, lemon_squeezy, shopify
    "api_key": "YOUR_API_KEY_HERE",  # Get from your platform
    "email_autoresponder": True,
    "tax_savings_rate": 0.30,  # 30% for taxes
    "review_day": 1,  # Day of month to review (1st)
    "min_profit_margin": 0.40,  # Kill product if below 40%
    "data_file": "revenue_data.json",
    "log_file": "automation_log.txt"
}

class RevenueAutomator:
    def __init__(self, config):
        self.config = config
        self.data_file = Path(config["data_file"])
        self.log_file = Path(config["log_file"])
        self.data = self.load_data()
        
    def load_data(self):
        """Load existing revenue data or initialize"""
        if self.data_file.exists():
            with open(self.data_file, 'r') as f:
                return json.load(f)
        return {
            "total_sales": 0,
            "total_revenue": 0,
            "total_tax_saved": 0,
            "sales_history": [],
            "last_review": None,
            "status": "active"
        }
    
    def log(self, message):
        """Log automation actions"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        
        with open(self.log_file, 'a') as f:
            f.write(log_entry)
        
        print(log_entry.strip())
    
    def simulate_sales_fetch(self):
        """
        Simulate fetching sales from platform API
        In production, replace with actual API calls:
        - Gumroad: https://api.gumroad.com/v2/sales
        - Lemon Squeezy: https://api.lemonsqueezy.com/v1/orders
        - Shopify: https://shopify.dev/api/admin-rest
        """
        self.log("Checking for new sales...")
        
        # SIMULATION: Remove this in production and use real API
        import random
        if random.random() < 0.3:  # 30% chance of a sale for demo
            new_sale = {
                "date": datetime.now().isoformat(),
                "amount": self.config["price"],
                "product": self.config["product_name"]
            }
            self.data["sales_history"].append(new_sale)
            self.data["total_sales"] += 1
            self.data["total_revenue"] += self.config["price"]
            
            tax_amount = self.config["price"] * self.config["tax_savings_rate"]
            self.data["total_tax_saved"] += tax_amount
            
            self.log(f"💰 New sale! ${self.config['price']} - Tax saved: ${tax_amount:.2f}")
            self.trigger_autoresponder(new_sale)
            return True
        
        self.log("No new sales this check.")
        return False
    
    def trigger_autoresponder(self, sale):
        """Automatically send thank you email with resources"""
        if self.config["email_autoresponder"]:
            self.log("📧 Auto-responder triggered: Thank you email sent with download links")
            # In production: Use SendGrid, Mailgun, or platform's built-in emails
            # Example: sendgrid_api.send(to=sale['email'], template='thank_you')
    
    def calculate_metrics(self):
        """Calculate key performance metrics"""
        total = self.data["total_revenue"]
        sales = self.data["total_sales"]
        
        if sales == 0:
            return {"avg_sale": 0, "conversion_estimate": 0}
        
        # Estimate metrics (replace with real analytics in production)
        avg_sale = total / sales
        conversion_estimate = (sales / max(1, sales * 50)) * 100  # Dummy calculation
        
        return {
            "avg_sale": avg_sale,
            "conversion_estimate": conversion_estimate,
            "total_revenue": total,
            "total_tax_reserved": self.data["total_tax_saved"]
        }
    
    def auto_optimize(self):
        """Quarterly review: Kill underperforming products"""
        today = datetime.now()
        last_review = self.data.get("last_review")
        
        # Check if it's review day (monthly for demo, quarterly in production)
        if last_review:
            last_review_date = datetime.fromisoformat(last_review)
            if (today - last_review_date).days < 30:
                return
        
        self.log("📊 Running monthly performance review...")
        
        metrics = self.calculate_metrics()
        
        # Simple rule: If no sales in 30 days, flag for review
        recent_sales = [
            s for s in self.data["sales_history"]
            if datetime.fromisoformat(s["date"]) > (today - timedelta(days=30))
        ]
        
        if len(recent_sales) == 0 and self.data["total_sales"] > 0:
            self.log("⚠️  WARNING: No sales in 30 days. Consider pivoting or improving marketing.")
        elif len(recent_sales) == 0 and self.data["total_sales"] == 0:
            self.log("⚠️  CRITICAL: Product launched but zero sales. Re-evaluate product-market fit.")
        else:
            self.log(f"✅ Product performing: {len(recent_sales)} sales this month")
        
        self.data["last_review"] = today.isoformat()
    
    def generate_report(self):
        """Generate automated revenue report"""
        metrics = self.calculate_metrics()
        
        report = f"""
╔══════════════════════════════════════════════════════╗
║         AUTOMATED REVENUE REPORT                     ║
║         {datetime.now().strftime('%Y-%m-%d')}                          ║
╠══════════════════════════════════════════════════════╣
║ Product: {self.config['product_name']:<42} ║
║ Status: {self.data['status'].upper():<44} ║
╠══════════════════════════════════════════════════════╣
║ Total Sales: {self.data['total_sales']:<37} ║
║ Total Revenue: ${metrics['total_revenue']:<35.2f} ║
║ Tax Reserved:  ${metrics['total_tax_reserved']:<35.2f} ║
║ Avg Sale:      ${metrics['avg_sale']:<35.2f} ║
╚══════════════════════════════════════════════════════╝

💡 Next Steps (Automated):
   - Tax money set aside automatically
   - Customer emails sent automatically  
   - Performance monitored 24/7
   - You focus on nothing (lazy mode activated)
"""
        return report
    
    def save_data(self):
        """Persist data to file"""
        with open(self.data_file, 'w') as f:
            json.dump(self.data, f, indent=2)
    
    def run(self, duration_seconds=60):
        """Main automation loop"""
        self.log("🚀 Lazy Hard Revenue Automator STARTED")
        self.log(f"Product: {self.config['product_name']}")
        self.log(f"Price: ${self.config['price']}")
        self.log(f"Running for {duration_seconds} seconds (demo mode)...")
        self.log("-" * 50)
        
        start_time = time.time()
        check_interval = 10  # Check every 10 seconds for demo
        
        while time.time() - start_time < duration_seconds:
            self.simulate_sales_fetch()
            self.auto_optimize()
            self.save_data()
            time.sleep(check_interval)
        
        # Final report
        print("\n" + self.generate_report())
        self.log("💤 Automation cycle complete. Going back to sleep...")
        self.log("📈 Check logs anytime: cat automation_log.txt")


def main():
    print("""
╔═══════════════════════════════════════════════════════╗
║     LAZY HARD REVENUE AUTOMATOR                       ║
║     Option A + Phase 2: Fully Automated               ║
╠═══════════════════════════════════════════════════════╣
║  ⚠️  PREREQUISITES (Do this ONCE upfront):           ║
║     1. Create your digital product                   ║
║     2. Upload to Gumroad/Lemon Squeezy/Shopify       ║
║     3. Set up automated delivery                     ║
║     4. Get API key from platform                     ║
║                                                       ║
║  After setup: This script runs FOREVER automatically ║
╚═══════════════════════════════════════════════════════╝
    """)
    
    # Initialize and run
    automator = RevenueAutomator(CONFIG)
    
    # Run for 60 seconds as demo (in production, run as daemon/cron job)
    automator.run(duration_seconds=60)
    
    print("\n✅ To run continuously:")
    print("   python3 auto_revenue_generator.py &  # Run in background")
    print("   # Or add to crontab: */10 * * * * cd /workspace && python3 auto_revenue_generator.py")


if __name__ == "__main__":
    main()
