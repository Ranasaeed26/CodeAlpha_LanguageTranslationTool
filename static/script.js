function copyText() {
    let text = document.getElementById("translatedText").innerText;

    navigator.clipboard.writeText(text);

    alert("Translation copied successfully!");
}