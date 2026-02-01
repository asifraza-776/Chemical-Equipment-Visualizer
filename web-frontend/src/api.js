export async function uploadCSV(file) {
  const formData = new FormData();
  formData.append("file", file);

  const res = await fetch("http://127.0.0.1:8000/api/upload/", {
    method: "POST",
    body: formData
  });

  return res.json();
}
