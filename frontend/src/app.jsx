import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { Toaster } from 'react-hot-toast';
import Navbar from './components/Navbar';
import Sidebar from './components/Sidebar';
import Dashboard from './pages/Dashboard';
import Login from './pages/Login';
import Register from './pages/Register';
import Profile from './pages/Profile';
import CreateProject from './pages/CreateProject';
import MyProjects from './pages/MyProjects';
import TeamResult from './pages/TeamResult';
import ProjectDetail from './pages/ProjectDetail';

const AppLayout = ({ children }) => {
  return (
    <div className="app-layout">
      <Navbar />
      <div className="app-container">
        <Sidebar />
        <main className="app-content">
          {children}
        </main>
      </div>
    </div>
  );
};

export default function App() {
  return (
    <>
      <Toaster 
        position="top-right" 
        toastOptions={{
          style: {
            background: '#1F2937',
            color: '#F9FAFB',
            border: '1px solid #242433',
            fontSize: '0.9rem',
            borderRadius: '0.5rem',
          },
        }} 
      />
      <Router>
        <Routes>
          {/* Auth routes without layout */}
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />

          {/* Main application routes with layout */}
          <Route path="/" element={<AppLayout><Dashboard /></AppLayout>} />
          <Route path="/profile" element={<AppLayout><Profile /></AppLayout>} />
          <Route path="/create-project" element={<AppLayout><CreateProject /></AppLayout>} />
          <Route path="/my-projects" element={<AppLayout><MyProjects /></AppLayout>} />
          <Route path="/projects/:projectId" element={<AppLayout><ProjectDetail /></AppLayout>} />
          <Route path="/team-result/:projectId" element={<AppLayout><TeamResult /></AppLayout>} />

          {/* Fallback */}
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </Router>
    </>
  );
}
