const chat = document.getElementById("chat")

function addMessage(role, text){

const div = document.createElement("div")

div.className = role
div.textContent = text

chat.appendChild(div)

chat.scrollTop = chat.scrollHeight
}

async function send(){

const input = document.getElementById("message")

const text = input.value.trim()

if(!text) return

addMessage("user", text)

input.value=""

const responseDiv = document.createElement("div")
responseDiv.className="assistant"

chat.appendChild(responseDiv)

const res = await fetch("/chat",{
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify({message:text})
})

const reader = res.body.getReader()
const decoder = new TextDecoder()

while(true){

const {done,value}=await reader.read()

if(done) break

const chunk = decoder.decode(value)

responseDiv.textContent += chunk

chat.scrollTop = chat.scrollHeight
}

}