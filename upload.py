from flask import Flask, request
import os

app = Flask(__name__)
os.makedirs("uploads", exist_ok=True)

@app.route("/")
def index():
    return '''
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <h2>Envoyer des fichiers au Codespace</h2>

    <input id="files" type="file" accept="image/*" multiple>
    <button onclick="envoyer()">Envoyer</button>

    <p id="status"></p>

    <script>
    async function envoyer() {
        const files = document.getElementById("files").files;
        const status = document.getElementById("status");

        if (!files.length) {
            status.textContent = "Sélectionne des fichiers.";
            return;
        }

        for (let i = 0; i < files.length; i++) {
            status.textContent =
                "Envoi " + (i + 1) + "/" + files.length +
                " : " + files[i].name;

            const data = new FormData();
            data.append("file", files[i]);

            const r = await fetch("/upload", {
                method: "POST",
                body: data
            });

            if (!r.ok) {
                status.textContent =
                    "Erreur avec " + files[i].name +
                    " (" + r.status + ")";
                return;
            }
        }

        status.textContent =
            "Terminé : " + files.length + " fichier(s) envoyé(s).";
    }
    </script>
    '''

@app.route("/upload", methods=["POST"])
def upload():
    f = request.files["file"]

    if not f.filename:
        return "Nom invalide", 400

    f.save(os.path.join("uploads", os.path.basename(f.filename)))
    return "OK"

app.run(host="0.0.0.0", port=8000)
