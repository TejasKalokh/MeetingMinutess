import React from 'react';
import { saveAs } from 'file-saver';
import { exportSummary } from '../services/api';

const SummaryPanel = ({ summary, filename }) => {
    const [exporting, setExporting] = React.useState(false);
    const [exportFormat, setExportFormat] = React.useState(null);

    const handleExport = async (format) => {
        try {
            setExporting(true);
            setExportFormat(format);

            const blob = await exportSummary(format, filename);
            const extension = format === 'markdown' ? 'md' : format;
            saveAs(blob, `meeting_summary.${extension}`);
        } catch (error) {
            console.error('Export failed:', error);
            alert('Export failed. Please try again.');
        } finally {
            setExporting(false);
            setExportFormat(null);
        }
    };

    const handleCopy = () => {
        const textToCopy = `
MEETING SUMMARY
===============

${summary.summary}

KEY POINTS
----------
${summary.key_points.map((point, i) => `${i + 1}. ${point}`).join('\n')}

ACTION ITEMS
------------
${summary.action_items.map((item, i) => `${i + 1}. ${item}`).join('\n')}

DECISIONS
---------
${summary.decisions.map((decision, i) => `${i + 1}. ${decision}`).join('\n')}
    `.trim();

        navigator.clipboard.writeText(textToCopy);
        alert('Summary copied to clipboard!');
    };

    if (!summary) {
        return (
            <div className="card h-full flex items-center justify-center">
                <div className="text-center">
                    <svg className="w-20 h-20 mx-auto mb-4 text-gray-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                    </svg>
                    <p className="text-gray-400 text-lg">Upload an audio file to generate summary</p>
                </div>
            </div>
        );
    }

    return (
        <div className="card h-full flex flex-col">
            <div className="flex items-center justify-between mb-6">
                <h2 className="text-2xl font-bold gradient-text">Summary & Exports</h2>

                <div className="flex space-x-2">
                    <button
                        onClick={handleCopy}
                        className="px-3 py-2 bg-dark-700 hover:bg-dark-600 rounded-lg transition-colors text-sm flex items-center space-x-2"
                        title="Copy to clipboard"
                    >
                        <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 16H6a2 2 0 01-2-2V6a2 2 0 012-2h8a2 2 0 012 2v2m-6 12h8a2 2 0 002-2v-8a2 2 0 00-2-2h-8a2 2 0 00-2 2v8a2 2 0 002 2z" />
                        </svg>
                        <span>Copy</span>
                    </button>

                    <button
                        onClick={() => handleExport('txt')}
                        disabled={exporting}
                        className="px-3 py-2 bg-dark-700 hover:bg-dark-600 rounded-lg transition-colors text-sm disabled:opacity-50"
                    >
                        {exporting && exportFormat === 'txt' ? 'Exporting...' : 'TXT'}
                    </button>

                    <button
                        onClick={() => handleExport('markdown')}
                        disabled={exporting}
                        className="px-3 py-2 bg-dark-700 hover:bg-dark-600 rounded-lg transition-colors text-sm disabled:opacity-50"
                    >
                        {exporting && exportFormat === 'markdown' ? 'Exporting...' : 'Markdown'}
                    </button>

                    <button
                        onClick={() => handleExport('pdf')}
                        disabled={exporting}
                        className="px-3 py-2 bg-primary-600 hover:bg-primary-700 rounded-lg transition-colors text-sm disabled:opacity-50"
                    >
                        {exporting && exportFormat === 'pdf' ? 'Exporting...' : 'PDF'}
                    </button>
                </div>
            </div>

            <div className="flex-1 overflow-y-auto space-y-6">
                {/* Executive Summary */}
                <div>
                    <h3 className="text-lg font-semibold text-primary-400 mb-3">Executive Summary</h3>
                    <p className="text-gray-300 leading-relaxed">{summary.summary}</p>
                </div>

                {/* Key Points */}
                {summary.key_points && summary.key_points.length > 0 && (
                    <div>
                        <h3 className="text-lg font-semibold text-primary-400 mb-3">Key Points</h3>
                        <ul className="space-y-2">
                            {summary.key_points.map((point, index) => (
                                <li key={index} className="flex items-start space-x-3">
                                    <span className="flex-shrink-0 w-6 h-6 rounded-full bg-primary-500/20 text-primary-400 flex items-center justify-center text-sm font-semibold">
                                        {index + 1}
                                    </span>
                                    <span className="text-gray-300 flex-1">{point}</span>
                                </li>
                            ))}
                        </ul>
                    </div>
                )}

                {/* Action Items */}
                {summary.action_items && summary.action_items.length > 0 && (
                    <div>
                        <h3 className="text-lg font-semibold text-primary-400 mb-3">Action Items</h3>
                        <ul className="space-y-2">
                            {summary.action_items.map((item, index) => (
                                <li key={index} className="flex items-start space-x-3">
                                    <input
                                        type="checkbox"
                                        className="mt-1 w-5 h-5 rounded border-dark-600 text-primary-500 focus:ring-primary-500 focus:ring-offset-dark-900"
                                    />
                                    <span className="text-gray-300 flex-1">{item}</span>
                                </li>
                            ))}
                        </ul>
                    </div>
                )}

                {/* Decisions */}
                {summary.decisions && summary.decisions.length > 0 && (
                    <div>
                        <h3 className="text-lg font-semibold text-primary-400 mb-3">Decisions</h3>
                        <ul className="space-y-2">
                            {summary.decisions.map((decision, index) => (
                                <li key={index} className="flex items-start space-x-3">
                                    <svg className="w-5 h-5 text-green-500 flex-shrink-0 mt-0.5" fill="currentColor" viewBox="0 0 20 20">
                                        <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
                                    </svg>
                                    <span className="text-gray-300 flex-1">{decision}</span>
                                </li>
                            ))}
                        </ul>
                    </div>
                )}

                {/* Participants */}
                {summary.participants && summary.participants.length > 0 && (
                    <div>
                        <h3 className="text-lg font-semibold text-primary-400 mb-3">Participants</h3>
                        <div className="flex flex-wrap gap-2">
                            {summary.participants.map((participant, index) => (
                                <span
                                    key={index}
                                    className="px-3 py-1 bg-dark-700 rounded-full text-sm text-gray-300"
                                >
                                    {participant}
                                </span>
                            ))}
                        </div>
                    </div>
                )}
            </div>
        </div>
    );
};

export default SummaryPanel;
