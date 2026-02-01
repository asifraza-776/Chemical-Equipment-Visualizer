import { uploadCSV } from "../api";

export default function UploadCSV({ setData }) {
  const handle = async (e) => {
    const data = await uploadCSV(e.target.files[0]);
    setData(data);
  };

  return <input type="file" onChange={handle} />;
}
