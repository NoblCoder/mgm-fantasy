/** @format */

import { BrowserRouter as Router, Routes, Route, Link } from "react-router-dom";
import "./App.css";

function App() {
  return (
    <Router>
      <div className='App'>
        <header className='App-header'>
          <h1>MGM Fantasy Football</h1>
          <nav>
            <Link to='/'>Draft Board</Link>
            <Link to='/roster'>My Roster</Link>
            <Link to='/waiver'>Waiver Wire</Link>
          </nav>
        </header>

        <Routes>
          <Route path='/' element={<DraftBoard />} />
          <Route path='/roster' element={<MyRoster />} />
          <Route path='/waiver' element={<WaiverWire />} />
        </Routes>
      </div>
    </Router>
  );
}

function DraftBoard() {
  return (
    <div className='page'>
      <h2>Draft War Room</h2>
      <p>Value-based drafting with live ADP tracking</p>
    </div>
  );
}

function MyRoster() {
  return (
    <div className='page'>
      <h2>My Roster</h2>
      <p>Sync with Sleeper API</p>
    </div>
  );
}

function WaiverWire() {
  return (
    <div className='page'>
      <h2>Waiver Wire Analysis</h2>
      <p>AI-powered waiver recommendations</p>
    </div>
  );
}

export default App;
