from flask import Flask, render_template_string, redirect, url_for

app = Flask(__name__)

@app.route('/')
def home():
    return render_template_string('''
    <html>
    <head>
        <title>UnicHosting | Free Hosting For Everyone</title>
        <style>
            body {
                background: linear-gradient(135deg, #000000, #0f4c81, #c41230);
                color: white;
                font-family: Arial, sans-serif;
                text-align: center;
                margin: 0;
                padding: 0;
            }
            nav {
                background-color: rgba(0, 0, 0, 0.6);
                display: flex;
                justify-content: center;
                padding: 15px;
                gap: 30px;
                font-size: 18px;
            }
            a {
                color: white;
                text-decoration: none;
                transition: 0.3s;
            }
            a:hover {
                color: #00ffff;
            }
            h1 {
                margin-top: 60px;
                font-size: 40px;
                text-shadow: 2px 2px #000;
            }
            .tagline {
                font-size: 18px;
                color: #ddd;
            }
            .section {
                margin-top: 40px;
                padding: 20px;
            }
            .plans {
                display: flex;
                justify-content: center;
                gap: 30px;
                flex-wrap: wrap;
            }
            .plan {
                background-color: rgba(255,255,255,0.1);
                border-radius: 12px;
                width: 250px;
                padding: 20px;
                box-shadow: 0 0 10px rgba(255,255,255,0.2);
            }
            .plan h3 {
                color: #00ffff;
            }
            footer {
                margin-top: 50px;
                font-size: 14px;
                color: #aaa;
            }
            button {
                background-color: #c41230;
                border: none;
                padding: 10px 20px;
                border-radius: 10px;
                color: white;
                cursor: pointer;
                transition: 0.3s;
            }
            button:hover {
                background-color: #0f4c81;
            }
        </style>
    </head>
    <body>
        <nav>
            <a href="/dashboard">Dashboard</a>
            <a href="https://discord.gg/yourinvite" target="_blank">Discord</a>
            <a href="/support">Support</a>
            <a href="/plans">Plans</a>
            <a href="/login">Login</a>
        </nav>
        <h1>Welcome to UnicHosting</h1>
        <div class="tagline">Free Hosting For Everyone | 24/7 | Fast | Secure Servers | Lifetime</div>

        <div class="section">
            <h2>Our Hosting Plans</h2>
            <div class="plans">
                <div class="plan">
                    <h3>Free Plan</h3>
                    <p>1GB RAM | 5GB Disk | 1vCPU</p>
                    <button>Claim Now</button>
                </div>
                <div class="plan">
                    <h3>Premium Plan</h3>
                    <p>4GB RAM | 25GB Disk | 2vCPU</p>
                    <button>Upgrade</button>
                </div>
                <div class="plan">
                    <h3>Elite Plan</h3>
                    <p>8GB RAM | 50GB Disk | 4vCPU</p>
                    <button>Contact Support</button>
                </div>
            </div>
        </div>

        <footer>© 2025 UnicHosting | All Rights Reserved</footer>
    </body>
    </html>
    ''')

@app.route('/dashboard')
def dashboard():
    return '<h2>UnicHosting Dashboard</h2><p>Your servers and stats will appear here soon.</p>'

@app.route('/support')
def support():
    return '<h2>Support Center</h2><p>Need help? Join our Discord or contact support@unichosting.com</p>'

@app.route('/plans')
def plans():
    return redirect(url_for('home'))

@app.route('/login')
def login():
    return '<h2>Login Page</h2><p>Login system coming soon!</p>'

@app.route('/health')
def health():
    return {'status': 'ok'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)

