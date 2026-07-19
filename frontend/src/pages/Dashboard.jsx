import Navbar from "../components/Navbar";
import Sidebar from "../components/Sidebar";
import UploadCard from "../components/UploadCard";
import ResultCard from "../components/ResultCard";
import GraphCard from "../components/GraphCard";

function Dashboard() {
  return (
    <div>

      <Navbar />

      <Sidebar />

      <UploadCard />

      <ResultCard />

      <GraphCard />

    </div>
  );
}

export default Dashboard;