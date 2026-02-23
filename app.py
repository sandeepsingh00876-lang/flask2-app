from flask import Flask, render_template_string

app = Flask(__name__)

html = """
<!DOCTYPE html>
<html>
<head>
    <title>A Special Question 💖</title>
    <style>
        body {
            text-align: center;
            font-family: 'Arial', sans-serif;
            background: linear-gradient(to right, #ff9a9e, #fad0c4);
            height: 100vh;
            overflow: hidden;
        }

        h1 {
            margin-top: 100px;
            font-size: 40px;
            color: white;
        }

        button {
            padding: 15px 30px;
            font-size: 20px;
            border: none;
            border-radius: 10px;
            cursor: pointer;
            position: absolute;
            transition: 0.3s;
        }

        #yes {
            background-color: #ff4d6d;
            color: white;
            left: 40%;
            top: 50%;
        }

        #yes:hover {
            transform: scale(1.1);
        }

        #no {
            background-color: #444;
            color: white;
            left: 55%;
            top: 50%;
        }

        #loveMessage {
            display: none;
            margin-top: 50px;
            font-size: 30px;
            color: white;
            animation: fadeIn 2s ease-in-out forwards;
        }

        @keyframes fadeIn {
            from {opacity: 0;}
            to {opacity: 1;}
        }
    </style>
</head>
<body>

<h1>Do you love me? 💖</h1>

<button id="yes" onclick="showLove()">Yes 💘</button>
<button id="no">No 💔</button>

<div id="loveMessage">
    😍 You just made me the happiest person alive! 💕<br>
    I promise to always make you smile ❤️
</div>

<script>
    function showLove() {
        document.getElementById("loveMessage").style.display = "block";
    }

    var noBtn = document.getElementById("no");

    noBtn.addEventListener("mouseover", function() {
        var x = Math.random() * (window.innerWidth - 100);
        var y = Math.random() * (window.innerHeight - 50);
        noBtn.style.left = x + "px";
        noBtn.style.top = y + "px";
    });
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)