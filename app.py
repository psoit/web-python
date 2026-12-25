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
  <p>Toto je ukázkový odstavec s <strong>tučným textem</strong>, <em>kurzívou</em> a jedním <a href="#">testovacím odkazem</a>.</p>
  
  <ul>
    <li>První položka odrážkového seznamu</li>
    <li>Druhá položka s <code>inline kódem</code></li>
    <li>Třetí položka seznamu</li>
  </ul>

  <blockquote>
    „Toto je ukázková citace pro otestování stylování blokového textu.“
  </blockquote>
</section>
       </body>
    </html>
    """

if __name__ == "__main__":
    app.run()
