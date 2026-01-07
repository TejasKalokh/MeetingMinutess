import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import AudioUpload from '../components/AudioUpload';
import SummaryPanel from '../components/SummaryPanel';
import { uploadAudio, processAudio } from '../services/api';

const AppPage = () => {
    const [isProcessing, setIsProcessing] = useState(false);
    const [summary, setSummary] = useState(null);
    const [transcript, setTranscript] = useState(null);
    const [filename, setFilename] = useState(null);
    const [progress, setProgress] = useState(0);
    const [statusMessage, setStatusMessage] = useState('');

    const handleFileSelect = async (file) => {
        try {
            setIsProcessing(true);
            setProgress(10);
            setStatusMessage('Uploading file...');

            // Upload file
            const uploadResponse = await uploadAudio(file);
            setFilename(uploadResponse.filename);
            setProgress(30);
            setStatusMessage('Transcribing audio...');

            // Process audio
            const processResponse = await processAudio(uploadResponse.filename);
            setProgress(80);
            setStatusMessage('Generating summary...');

            // Set results
            setTranscript(processResponse.transcript);
            setSummary(processResponse.summary);
            setProgress(100);
            setStatusMessage('Complete!');

            setTimeout(() => {
                setProgress(0);
                setStatusMessage('');
            }, 2000);

        } catch (error) {
            console.error('Processing error:', error);
            alert('Failed to process audio. Please try again.');
            setProgress(0);
            setStatusMessage('');
        } finally {
            setIsProcessing(false);
        }
    };

    return (
        <div className="min-h-screen">
            {/* Navigation */}
            <nav className="border-b border-dark-800">
                <div className="container mx-auto px-6 py-4">
                    <div className="flex items-center justify-between">
                        <Link to="/" className="flex items-center space-x-2">
                            <svg className="w-8 h-8 text-primary-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                            </svg>
                            <span className="text-2xl font-bold gradient-text font-display">SmartMeet</span>
                        </Link>

                        <Link to="/" className="text-gray-400 hover:text-primary-400 transition-colors">
                            ← Back to Home
                        </Link>
                    </div>
                </div>
            </nav>

            {/* Main Content */}
            <div className="container mx-auto px-6 py-8">
                <div className="grid lg:grid-cols-2 gap-8 h-[calc(100vh-200px)]">
                    {/* Left Panel - Upload */}
                    <div className="flex flex-col">
                        <h2 className="text-2xl font-bold mb-4">Upload or paste transcript</h2>

                        <AudioUpload
                            onFileSelect={handleFileSelect}
                            isProcessing={isProcessing}
                        />

                        {/* Progress Bar */}
                        {isProcessing && (
                            <div className="mt-6 card">
                                <div className="mb-2 flex items-center justify-between">
                                    <span className="text-sm font-medium text-gray-300">{statusMessage}</span>
                                    <span className="text-sm text-gray-400">{progress}%</span>
                                </div>
                                <div className="w-full bg-dark-700 rounded-full h-2.5">
                                    <div
                                        className="bg-gradient-to-r from-primary-600 to-primary-500 h-2.5 rounded-full transition-all duration-500"
                                        style={{ width: `${progress}%` }}
                                    ></div>
                                </div>
                            </div>
                        )}

                        {/* Transcript Display */}
                        {transcript && !isProcessing && (
                            <div className="mt-6 card flex-1 overflow-hidden flex flex-col">
                                <h3 className="text-lg font-semibold text-primary-400 mb-3">Full Transcript</h3>
                                <div className="flex-1 overflow-y-auto">
                                    <pre className="text-sm text-gray-300 whitespace-pre-wrap font-mono">
                                        {transcript.transcript}
                                    </pre>
                                </div>
                                <div className="mt-4 pt-4 border-t border-dark-700 text-sm text-gray-400">
                                    Duration: {Math.floor(transcript.duration / 60)}:{String(Math.floor(transcript.duration % 60)).padStart(2, '0')} |
                                    Language: {transcript.language || 'Auto-detected'}
                                </div>
                            </div>
                        )}
                    </div>

                    {/* Right Panel - Summary */}
                    <div className="flex flex-col">
                        <SummaryPanel summary={summary} filename={filename} />
                    </div>
                </div>
            </div>
        </div>
    );
};

export default AppPage;
