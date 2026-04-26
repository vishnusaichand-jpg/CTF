import React, { useState } from 'react';
import { 
  Shield, 
  Search, 
  Lock, 
  Terminal, 
  FileSearch, 
  Cpu, 
  Globe, 
  Zap,
  Activity,
  Box
} from 'lucide-react';
import axios from 'axios';

const API_BASE = "http://localhost:8000/api";

function App() {
  const [activeTab, setActiveTab] = useState('dashboard');
  const [cryptoInput, setCryptoInput] = useState('');
  const [webUrl, setWebUrl] = useState('');
  const [results, setResults] = useState({ crypto: null, web: null, forensics: null });
  const [loading, setLoading] = useState(false);

  const handleCryptoDecode = async () => {
    setLoading(true);
    try {
      const formData = new FormData();
      formData.append('text', cryptoInput);
      const res = await axios.post(`${API_BASE}/crypto/decode`, formData);
      setResults(prev => ({ ...prev, crypto: res.data }));
    } catch (err) {
      console.error(err);
    }
    setLoading(false);
  };

  const handleWebScan = async () => {
    setLoading(true);
    try {
      const formData = new FormData();
      formData.append('url', webUrl);
      const res = await axios.post(`${API_BASE}/web/scan`, formData);
      setResults(prev => ({ ...prev, web: res.data }));
    } catch (err) {
      console.error(err);
    }
    setLoading(false);
  };

  const renderTabContent = () => {
    switch (activeTab) {
      case 'dashboard':
        return (
          <div className="dashboard-grid">
            <div className="card">
              <h3 className="card-title"><Activity size={20} /> System Status</h3>
              <p>Engine: <span style={{color: '#00ff00'}}>Active</span></p>
              <p>Modules Loaded: 9/9</p>
              <p>Ready for Repu Event!</p>
            </div>
            <div className="card">
              <h3 className="card-title"><Zap size={20} /> Quick Actions</h3>
              <button onClick={() => setActiveTab('web')}>New Scan</button>
              <button style={{marginLeft: '10px'}} onClick={() => setActiveTab('crypto')}>Decode Cipher</button>
            </div>
          </div>
        );
      case 'web':
        return (
          <div className="card">
            <h3 className="card-title"><Globe size={20} /> Web Security Scanner</h3>
            <input 
              type="text" 
              placeholder="Enter Target URL (e.g. http://challenge.ctf.com)" 
              value={webUrl}
              onChange={(e) => setWebUrl(e.target.value)}
            />
            <button onClick={handleWebScan} disabled={loading}>
              {loading ? "Scanning..." : "Launch Scan"}
            </button>
            {results.web && (
              <div className="result-area">
                <pre>{JSON.stringify(results.web, null, 2)}</pre>
              </div>
            )}
          </div>
        );
      case 'crypto':
        return (
          <div className="card">
            <h3 className="card-title"><Lock size={20} /> Crypto Decoder</h3>
            <textarea 
              placeholder="Paste Encoded String Here..." 
              rows="5"
              value={cryptoInput}
              onChange={(e) => setCryptoInput(e.target.value)}
            />
            <button onClick={handleCryptoDecode} disabled={loading}>
              {loading ? "Decoding..." : "Auto-Solve"}
            </button>
            {results.crypto && (
              <div className="result-area">
                <h4>Potential Results:</h4>
                {results.crypto.results.map((r, i) => (
                  <div key={i} style={{marginBottom: '10px'}}>
                    <strong>{r.method}:</strong> <span className="flag-highlight">{r.output}</span>
                  </div>
                ))}
              </div>
            )}
          </div>
        );
      case 'forensics':
        return (
          <div className="card">
            <h3 className="card-title"><FileSearch size={20} /> Digital Forensics</h3>
            <p style={{color: 'var(--text-dim)'}}>Upload a file to extract metadata, strings, and hidden data.</p>
            <div style={{border: '2px dashed var(--glass-border)', padding: '40px', textAlign: 'center', borderRadius: '15px', marginTop: '20px'}}>
               <p>Drag & Drop File Here</p>
               <input type="file" style={{display: 'none'}} id="fileUpload" />
               <button onClick={() => document.getElementById('fileUpload').click()} style={{marginTop: '10px'}}>Select File</button>
            </div>
          </div>
        );
      default:
        return <div>Module Under Development</div>;
    }
  };

  return (
    <div className="app-container">
      <div className="sidebar">
        <h2 style={{color: 'var(--accent-color)', marginBottom: '30px'}}>VULCAN-X</h2>
        <div className={`nav-item ${activeTab === 'dashboard' ? 'active' : ''}`} onClick={() => setActiveTab('dashboard')}>
          <Shield size={18} /> Dashboard
        </div>
        <div className={`nav-item ${activeTab === 'web' ? 'active' : ''}`} onClick={() => setActiveTab('web')}>
          <Globe size={18} /> Web Security
        </div>
        <div className={`nav-item ${activeTab === 'crypto' ? 'active' : ''}`} onClick={() => setActiveTab('crypto')}>
          <Lock size={18} /> Cryptography
        </div>
        <div className={`nav-item ${activeTab === 'forensics' ? 'active' : ''}`} onClick={() => setActiveTab('forensics')}>
          <FileSearch size={18} /> Forensics
        </div>
        <div className={`nav-item ${activeTab === 'binary' ? 'active' : ''}`} onClick={() => setActiveTab('binary')}>
          <Cpu size={18} /> Binary/RE
        </div>
        <div className={`nav-item ${activeTab === 'blockchain' ? 'active' : ''}`} onClick={() => setActiveTab('blockchain')}>
          <Box size={18} /> Blockchain
        </div>
      </div>

      <div className="main-content">
        <div className="header">
          <h1>{activeTab.replace(/^\w/, (c) => c.toUpperCase())} Control Center</h1>
          <div style={{display: 'flex', alignItems: 'center', gap: '15px'}}>
            <span className="status-dot"></span>
            <span style={{fontSize: '0.8rem'}}>ENGINE CONNECTED</span>
          </div>
        </div>

        <div className="content-area">
          {renderTabContent()}
        </div>
      </div>
    </div>
  );
}

export default App;
