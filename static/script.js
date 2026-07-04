function copyText() {

    let text = document.getElementById("translatedText").innerText;

    if(text.trim() === ""){
        alert("There is no translated text to copy.");
        return;
    }

    navigator.clipboard.writeText(text);

    alert("Translation copied successfully!");
}