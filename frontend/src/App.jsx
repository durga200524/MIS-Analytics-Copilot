import { BrowserRouter, Routes, Route } from "react-router-dom";

import Dashboard from "./pages/Dashboard";
import UploadExcel from "./pages/UploadExcel";
import AICopilot from "./pages/AICopilot";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        {/* Dashboard */}
        <Route path="/" element={<Dashboard />} />

        {/* Upload Excel */}
        <Route path="/upload" element={<UploadExcel />} />

        {/* AI Copilot */}
        <Route path="/copilot" element={<AICopilot />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;