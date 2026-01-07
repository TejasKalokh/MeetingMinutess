import React from 'react';
import { Link } from 'react-router-dom';

const Home = () => {
    return (
        <div className="min-h-screen">
            {/* Navigation */}
            <nav className="container mx-auto px-6 py-6">
                <div className="flex items-center justify-between">
                    <div className="flex items-center space-x-2">
                        <svg className="w-8 h-8 text-primary-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                        </svg>
                        <span className="text-2xl font-bold gradient-text font-display">SmartMeet</span>
                    </div>

                    <div className="hidden md:flex items-center space-x-8">
                        <a href="#home" className="text-gray-300 hover:text-primary-400 transition-colors">Home</a>
                        <a href="#features" className="text-gray-300 hover:text-primary-400 transition-colors">Features</a>
                        <a href="#how-it-works" className="text-gray-300 hover:text-primary-400 transition-colors">How it Works</a>
                        <Link to="/app" className="text-gray-300 hover:text-primary-400 transition-colors">App</Link>
                    </div>

                    <Link to="/app" className="btn-primary">
                        Get started
                    </Link>
                </div>
            </nav>

            {/* Hero Section */}
            <section id="home" className="container mx-auto px-6 py-20 text-center">
                <div className="max-w-4xl mx-auto animate-fade-in">
                    <h1 className="text-6xl md:text-7xl font-bold mb-6 font-display">
                        Turn meetings into{' '}
                        <span className="gradient-text">crisp summaries</span>
                    </h1>

                    <p className="text-xl text-gray-400 mb-10 max-w-2xl mx-auto">
                        Upload a recording or paste transcripts to get highlights, action items, and decisions.
                        Save hours of manual note-taking with AI-powered summarization.
                    </p>

                    <div className="flex flex-col sm:flex-row items-center justify-center space-y-4 sm:space-y-0 sm:space-x-4">
                        <Link to="/app" className="btn-primary text-lg px-8 py-4">
                            Get started free
                        </Link>
                        <a href="#how-it-works" className="btn-secondary text-lg px-8 py-4">
                            See how it works
                        </a>
                    </div>
                </div>

                {/* Demo Preview */}
                <div className="mt-20 max-w-5xl mx-auto animate-slide-up">
                    <div className="card p-2">
                        <div className="bg-dark-900 rounded-lg p-8 border border-dark-700">
                            <div className="flex items-center space-x-2 mb-4">
                                <div className="w-3 h-3 rounded-full bg-red-500"></div>
                                <div className="w-3 h-3 rounded-full bg-yellow-500"></div>
                                <div className="w-3 h-3 rounded-full bg-green-500"></div>
                            </div>
                            <div className="text-left space-y-4">
                                <div className="shimmer h-4 bg-dark-700 rounded w-3/4"></div>
                                <div className="shimmer h-4 bg-dark-700 rounded w-full"></div>
                                <div className="shimmer h-4 bg-dark-700 rounded w-5/6"></div>
                            </div>
                        </div>
                    </div>
                </div>
            </section>

            {/* Features Section */}
            <section id="features" className="container mx-auto px-6 py-20">
                <div className="text-center mb-16">
                    <h2 className="text-4xl md:text-5xl font-bold mb-4 font-display">
                        Powerful <span className="gradient-text">Features</span>
                    </h2>
                    <p className="text-xl text-gray-400">Everything you need for efficient meeting management</p>
                </div>

                <div className="grid md:grid-cols-3 gap-8">
                    <div className="card hover:scale-105 transition-transform">
                        <div className="w-12 h-12 bg-primary-500/20 rounded-lg flex items-center justify-center mb-4">
                            <svg className="w-6 h-6 text-primary-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 11a7 7 0 01-7 7m0 0a7 7 0 01-7-7m7 7v4m0 0H8m4 0h4m-4-8a3 3 0 01-3-3V5a3 3 0 116 0v6a3 3 0 01-3 3z" />
                            </svg>
                        </div>
                        <h3 className="text-xl font-semibold mb-2">AI Transcription</h3>
                        <p className="text-gray-400">Automatic speech-to-text conversion using OpenAI Whisper with high accuracy</p>
                    </div>

                    <div className="card hover:scale-105 transition-transform">
                        <div className="w-12 h-12 bg-primary-500/20 rounded-lg flex items-center justify-center mb-4">
                            <svg className="w-6 h-6 text-primary-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                            </svg>
                        </div>
                        <h3 className="text-xl font-semibold mb-2">Smart Summarization</h3>
                        <p className="text-gray-400">Extract key points, action items, and decisions automatically</p>
                    </div>

                    <div className="card hover:scale-105 transition-transform">
                        <div className="w-12 h-12 bg-primary-500/20 rounded-lg flex items-center justify-center mb-4">
                            <svg className="w-6 h-6 text-primary-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4" />
                            </svg>
                        </div>
                        <h3 className="text-xl font-semibold mb-2">Multi-Format Export</h3>
                        <p className="text-gray-400">Download summaries as PDF, DOCX, Markdown, or plain text</p>
                    </div>
                </div>
            </section>

            {/* How It Works Section */}
            <section id="how-it-works" className="container mx-auto px-6 py-20">
                <div className="text-center mb-16">
                    <h2 className="text-4xl md:text-5xl font-bold mb-4 font-display">
                        How It <span className="gradient-text">Works</span>
                    </h2>
                    <p className="text-xl text-gray-400">Simple, fast, and efficient</p>
                </div>

                <div className="max-w-4xl mx-auto space-y-12">
                    <div className="flex items-start space-x-6">
                        <div className="flex-shrink-0 w-12 h-12 bg-primary-500 rounded-full flex items-center justify-center text-xl font-bold">
                            1
                        </div>
                        <div>
                            <h3 className="text-2xl font-semibold mb-2">Upload Your Recording</h3>
                            <p className="text-gray-400">Drag and drop your meeting audio or video file. Supports MP3, WAV, M4A, and more.</p>
                        </div>
                    </div>

                    <div className="flex items-start space-x-6">
                        <div className="flex-shrink-0 w-12 h-12 bg-primary-500 rounded-full flex items-center justify-center text-xl font-bold">
                            2
                        </div>
                        <div>
                            <h3 className="text-2xl font-semibold mb-2">AI Processing</h3>
                            <p className="text-gray-400">Our AI transcribes the audio and analyzes the content to extract meaningful insights.</p>
                        </div>
                    </div>

                    <div className="flex items-start space-x-6">
                        <div className="flex-shrink-0 w-12 h-12 bg-primary-500 rounded-full flex items-center justify-center text-xl font-bold">
                            3
                        </div>
                        <div>
                            <h3 className="text-2xl font-semibold mb-2">Get Your Summary</h3>
                            <p className="text-gray-400">Receive a structured summary with key points, action items, and decisions. Export in your preferred format.</p>
                        </div>
                    </div>
                </div>

                <div className="text-center mt-16">
                    <Link to="/app" className="btn-primary text-lg px-8 py-4">
                        Try it now
                    </Link>
                </div>
            </section>

            {/* Footer */}
            <footer className="border-t border-dark-800 mt-20">
                <div className="container mx-auto px-6 py-8">
                    <div className="flex flex-col md:flex-row items-center justify-between">
                        <div className="flex items-center space-x-2 mb-4 md:mb-0">
                            <svg className="w-6 h-6 text-primary-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                            </svg>
                            <span className="font-bold gradient-text">SmartMeet</span>
                        </div>
                        <p className="text-gray-500 text-sm">
                            © 2026 SmartMeet. AI-Powered Meeting Summarizer.
                        </p>
                    </div>
                </div>
            </footer>
        </div>
    );
};

export default Home;
