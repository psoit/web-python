from flask import Flask

app = Flask(__name__)

@app.route("/")
def uvitani():
    return """
    <html>
        <head><title>Test Python na Renderu i edituji.</title></head>
        <body style="font-family: sans-serif; text-align: center; margin-top: 50px;">
            <h1>Ahoj! Můj Python web běží na Renderu a už ho i edituji!</h1>
            <p>Tento web byl nasazen bez omezení kapacity.</p>
<section class="test-section">
  <h2>Testovací nadpis sekce</h2>
  <p>Toto je ukázkový odstavec s <strong>tučným textem</strong> a <em>kurzívou</em>.</p>
  
  <ul style="list-style-type: disc; padding-left: 20px;">
    <li>První položka odrážkového seznamu</li>
    <li>Druhá položka s <code>inline kódem</code></li>
    <li>Třetí položka seznamu</li>
  </ul>
</section>
       </body>
    </html>
    """

if __name__ == "__main__":
    app.run()
