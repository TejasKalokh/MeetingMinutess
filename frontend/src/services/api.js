import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

const api = axios.create({
    baseURL: API_BASE_URL,
    headers: {
        'Content-Type': 'application/json',
    },
});

export const uploadAudio = async (file) => {
    const formData = new FormData();
    formData.append('file', file);

    const response = await axios.post(`${API_BASE_URL}/upload-audio`, formData, {
        headers: {
            'Content-Type': 'multipart/form-data',
        },
    });

    return response.data;
};

export const processAudio = async (filename) => {
    const response = await api.post(`/process-audio?filename=${filename}`);
    return response.data;
};

export const exportSummary = async (format, filename, meetingTitle = 'Meeting Summary') => {
    const response = await axios.get(
        `${API_BASE_URL}/export/${format}`,
        {
            params: { filename, meeting_title: meetingTitle },
            responseType: 'blob',
        }
    );

    return response.data;
};

export const cleanupFile = async (filename) => {
    const response = await api.delete(`/cleanup/${filename}`);
    return response.data;
};

export default api;
