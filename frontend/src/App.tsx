import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom'
import './App.css'

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gradient-to-br from-slate-900 to-slate-800">
        <header className="bg-slate-900 shadow-lg border-b border-slate-700">
          <div className="max-w-7xl mx-auto px-6 py-4">
            <h1 className="text-3xl font-bold text-white">
              🔐 Network Security Learning Platform
            </h1>
            <p className="text-slate-400 mt-1">
              Interactive learning with AI-guided security analysis
            </p>
          </div>
        </header>

        <main className="max-w-7xl mx-auto px-6 py-8">
          <Routes>
            <Route path="/" element={<HomePage />} />
            {/* Additional routes will be added here */}
          </Routes>
        </main>
      </div>
    </Router>
  )
}

function HomePage() {
  return (
    <div className="text-center py-20">
      <h2 className="text-4xl font-bold text-white mb-4">
        Welcome to Network Security Lab
      </h2>
      <p className="text-xl text-slate-300 mb-8">
        Learn network design and cybersecurity with interactive AI guidance
      </p>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <Card 
          title="🏗️ Design Networks" 
          description="Create network topologies with drag-and-drop interface"
        />
        <Card 
          title="🤖 AI Analysis" 
          description="Get intelligent feedback on your network designs"
        />
        <Card 
          title="📚 Learn" 
          description="Understand networking concepts and security practices"
        />
      </div>
    </div>
  )
}

interface CardProps {
  title: string
  description: string
}

function Card({ title, description }: CardProps) {
  return (
    <div className="bg-slate-800 rounded-lg p-6 hover:bg-slate-700 transition-colors border border-slate-700">
      <h3 className="text-xl font-bold text-white mb-2">{title}</h3>
      <p className="text-slate-400">{description}</p>
    </div>
  )
}

export default App
