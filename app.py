from flask import Flask

app = Flask(__name__)

style = """
<style>
    * { box-sizing: border-box; }
    body {
        margin: 0;
        font-family: Arial, sans-serif;
        background: linear-gradient(135deg, #000000, #222222, #000000);
        color: black;
        text-align: center;
        min-height: 100vh;
        padding: 20px;
    }
    .box {
        max-width: 550px;
        margin: 40px auto;
        background: #ffffff;
        padding: 35px 25px;
        border-radius: 30px;
        border: 3px solid #000000;
        box-shadow: 0 0 40px rgba(255,255,255,0.4);
    }
    .logo { font-size: 60px; }
    h1 { color: #000000; font-size: 48px; margin: 5px 0; letter-spacing: 1px; }
    h2 { font-size: 32px; margin: 5px 0; }
    p { color: #555555; font-size: 17px; }
    .badge {
        display: inline-block;
        background: black;
        color: white;
        padding: 8px 18px;
        border-radius: 30px;
        font-size: 14px;
        margin-bottom: 15px;
    }
    .grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 12px;
        margin: 20px 0;
    }
    .price {
        background: #000000;
        color: white;
        padding: 18px 10px;
        border-radius: 18px;
        font-weight: bold;
    }
    .price span { display: block; font-size: 22px; margin-top: 5px; }
    .price small { color: #cccccc; font-weight: normal; }
    button, .btn {
        display: block;
        background: #000000;
        color: white;
        border: 2px solid black;
        padding: 17px;
        font-size: 18px;
        font-weight: bold;
        border-radius: 16px;
        cursor: pointer;
        margin: 12px auto;
        width: 100%;
        text-decoration: none;
        transition: 0.3s;
    }
    button:hover, .btn:hover {
        background: white;
        color: black;
        transform: scale(1.03);
    }
    .white-btn { background: white; color: black; }
    .white-btn:hover { background: black; color: white; }
    input, select {
        width: 100%;
        padding: 16px;
        margin: 10px 0;
        border-radius: 14px;
        border: 2px solid black;
        font-size: 16px;
        background: #f5f5f5;
    }
    .stat {
        background: #f0f0f0;
        border: 2px solid black;
        padding: 18px;
        margin: 12px 0;
        border-radius: 18px;
        font-size: 18px;
        font-weight: bold;
    }
</style>
"""

def page(title, content):
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>{title}</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        {style}
    </head>
    <body>
        <div class="box">{content}</div>
    </body>
    </html>
    """

@app.route("/")
def home():
    return page("DataHub", """
        <div class="logo">🖤</div>
        <div class="badge">⚡ FAST • CHEAP • RELIABLE</div>
        <h1>DataHub</h1>
        <p>Fast & Affordable Data Bundles<br>For MTN, Telecel & AirtelTigo</p>

        <div class="grid">
            <div class="price">MTN 1GB <span>GH₵5</span><small>Non-expiry</small></div>
            <div class="price">MTN 2GB <span>GH₵10</span><small>Non-expiry</small></div>
            <div class="price">MTN 5GB <span>GH₵25</span><small>Non-expiry</small></div>
            <div class="price">MTN 10GB <span>GH₵45</span><small>Non-expiry</small></div>
            <div class="price">Telecel 1GB <span>GH₵5</span><small>Non-expiry</small></div>
            <div class="price">AirtelTigo 1GB <span>GH₵5</span><small>Non-expiry</small></div>
        </div>

        <a class="btn" href="/customer">👤 Customer Portal</a>
        <a class="btn white-btn" href="/admin">🏢 Admin Office</a>
        <a class="btn" href="/agent">🧑‍💼 Agent Portal</a>
        <a class="btn white-btn" href="/sub-agent">👥 Sub Agent Portal</a>

        <p>📞 Support: 055 XXX XXXX</p>
    """)

@app.route("/customer")
def customer():
    return page("Customer Portal", """
        <div class="logo">👤</div>
        <h2>Customer Portal</h2>
        <p>Buy your data in seconds</p>
        <input placeholder="📱 Enter Phone Number">
        <select>
            <option>Select Network</option>
            <option>MTN</option>
            <option>Telecel</option>
            <option>AirtelTigo</option>
        </select>
        <select>
            <option>Select Bundle</option>
            <option>1GB - GH₵5</option>
            <option>2GB - GH₵10</option>
            <option>5GB - GH₵25</option>
            <option>10GB - GH₵45</option>
        </select>
        <button>🛒 Buy Data Now</button>
        <a class="btn white-btn" href="/">⬅ Back Home</a>
    """)

@app.route("/admin")
def admin():
    return page("Admin Office", """
        <div class="logo">🏢</div>
        <h2>Admin Office</h2>
        <p>Welcome Boss 👑</p>
        <input placeholder="Admin Username">
        <input type="password" placeholder="Admin Password">
        <button>🔐 Login</button>
        <div class="stat">💰 Total Sales: GH₵0</div>
        <div class="stat">👤 Total Customers: 0</div>
        <div class="stat">🧑‍💼 Total Agents: 0</div>
        <div class="stat">👥 Total Sub Agents: 0</div>
        <a class="btn white-btn" href="/">⬅ Back Home</a>
    """)

@app.route("/agent")
def agent():
    return page("Agent Portal", """
        <div class="logo">🧑‍💼</div>
        <h2>Agent Portal</h2>
        <p>Sell data, make money 💰</p>
        <input placeholder="Agent Username">
        <input type="password" placeholder="Agent Password">
        <button>🔐 Login</button>
        <div class="stat">💰 My Balance: GH₵0</div>
        <div class="stat">🛒 My Sales: 0</div>
        <div class="stat">👥 My Sub Agents: 0</div>
        <a class="btn white-btn" href="/">⬅ Back Home</a>
    """)

@app.route("/sub-agent")
def sub_agent():
    return page("Sub Agent Portal", """
        <div class="logo">👥</div>
        <h2>Sub Agent Portal</h2>
        <p>Sell data, make money 💰</p>
        <input placeholder="Sub Agent Username">
        <input type="password" placeholder="Sub Agent Password">
        <button>🔐 Login</button>
        <div class="stat">💰 My Balance: GH₵0</div>
        <div class="stat">🛒 My Sales: 0</div>
        <a class="btn white-btn" href="/">⬅ Back Home</a>
    """)

if __name__ == "__main__":
    app.run(debug=True, port=8000)