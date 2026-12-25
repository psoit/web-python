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
            <p>Pokud chcete, můžete si ho zkopírovat a upravit podle svých potřeb.</p>
            <p>Stačí kliknout na tlačítko níže a stáhnout si zdrojový kód.</p>
        </body>
    </html>
    """

if __name__ == "__main__":
    app.run()
