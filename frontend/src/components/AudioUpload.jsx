import React, { useState, useRef } from 'react';

const AudioUpload = ({ onFileSelect, isProcessing }) => {
    const [dragActive, setDragActive] = useState(false);
    const [selectedFile, setSelectedFile] = useState(null);
    const fileInputRef = useRef(null);

    const handleDrag = (e) => {
        e.preventDefault();
        e.stopPropagation();
        if (e.type === "dragenter" || e.type === "dragover") {
            setDragActive(true);
        } else if (e.type === "dragleave") {
            setDragActive(false);
        }
    };

    const handleDrop = (e) => {
        e.preventDefault();
        e.stopPropagation();
        setDragActive(false);

        if (e.dataTransfer.files && e.dataTransfer.files[0]) {
            handleFile(e.dataTransfer.files[0]);
        }
    };

    const handleChange = (e) => {
        e.preventDefault();
        if (e.target.files && e.target.files[0]) {
            handleFile(e.target.files[0]);
        }
    };

    const handleFile = (file) => {
        const allowedTypes = ['audio/', 'video/'];
        const isAllowed = allowedTypes.some(type => file.type.startsWith(type));

        if (!isAllowed) {
            alert('Please upload an audio or video file');
            return;
        }

        setSelectedFile(file);
        onFileSelect(file);
    };

    const onButtonClick = () => {
        fileInputRef.current.click();
    };

    const formatFileSize = (bytes) => {
        if (bytes === 0) return '0 Bytes';
        const k = 1024;
        const sizes = ['Bytes', 'KB', 'MB', 'GB'];
        const i = Math.floor(Math.log(bytes) / Math.log(k));
        return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
    };

    return (
        <div className="w-full">
            <form
                onDragEnter={handleDrag}
                onDragLeave={handleDrag}
                onDragOver={handleDrag}
                onDrop={handleDrop}
                className="relative"
            >
                <input
                    ref={fileInputRef}
                    type="file"
                    className="hidden"
                    accept="audio/*,video/*,.mp3,.wav,.m4a,.ogg,.flac,.webm,.mp4"
                    onChange={handleChange}
                    disabled={isProcessing}
                />

                <div
                    className={`
            card cursor-pointer transition-all duration-300
            ${dragActive ? 'border-primary-500 bg-primary-500/10 scale-105' : 'border-dark-700'}
            ${isProcessing ? 'opacity-50 cursor-not-allowed' : 'hover:border-primary-600'}
          `}
                    onClick={!isProcessing ? onButtonClick : undefined}
                >
                    <div className="flex flex-col items-center justify-center py-8">
                        {/* Upload Icon */}
                        <svg
                            className={`w-16 h-16 mb-4 transition-colors ${dragActive ? 'text-primary-500' : 'text-gray-400'
                                }`}
                            fill="none"
                            stroke="currentColor"
                            viewBox="0 0 24 24"
                        >
                            <path
                                strokeLinecap="round"
                                strokeLinejoin="round"
                                strokeWidth={2}
                                d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12"
                            />
                        </svg>

                        <p className="text-lg font-semibold text-gray-200 mb-2">
                            {dragActive ? 'Drop your file here' : 'Upload or paste transcript'}
                        </p>

                        <p className="text-sm text-gray-400 mb-4">
                            Drag and drop audio, video, or subtitle files
                        </p>

                        <button
                            type="button"
                            className="btn-secondary text-sm"
                            onClick={onButtonClick}
                            disabled={isProcessing}
                        >
                            Select File
                        </button>
                    </div>

                    {selectedFile && (
                        <div className="mt-4 pt-4 border-t border-dark-700">
                            <div className="flex items-center justify-between">
                                <div className="flex items-center space-x-3">
                                    <svg className="w-8 h-8 text-primary-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19V6l12-3v13M9 19c0 1.105-1.343 2-3 2s-3-.895-3-2 1.343-2 3-2 3 .895 3 2zm12-3c0 1.105-1.343 2-3 2s-3-.895-3-2 1.343-2 3-2 3 .895 3 2zM9 10l12-3" />
                                    </svg>
                                    <div>
                                        <p className="text-sm font-medium text-gray-200">{selectedFile.name}</p>
                                        <p className="text-xs text-gray-500">{formatFileSize(selectedFile.size)}</p>
                                    </div>
                                </div>

                                {isProcessing && (
                                    <div className="flex items-center space-x-2">
                                        <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-primary-500"></div>
                                        <span className="text-sm text-gray-400">Processing...</span>
                                    </div>
                                )}
                            </div>
                        </div>
                    )}
                </div>
            </form>
        </div>
    );
};

export default AudioUpload;
