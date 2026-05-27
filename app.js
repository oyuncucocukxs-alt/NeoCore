async function run(){
  const code = document.getElementById('code').value;

  const res = await fetch('http://localhost:8000/run', {
    method:'POST',
    headers:{'Content-Type':'application/json'},
    body: JSON.stringify({code})
  });

  const data = await res.json();
  document.getElementById('out').innerText = data.stdout || data.stderr;
}
