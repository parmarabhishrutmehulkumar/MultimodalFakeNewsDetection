const BASE_URL = 'http://localhost:8000/api';

const api = {
    async request(endpoint, options = {}) {
        const token = localStorage.getItem('token');
        const headers = {
            'Content-Type': 'application/json',
            ...options.headers,
        };

        if (token) {
            headers['Authorization'] = `Bearer ${token}`;
        }

        const config = {
            ...options,
            headers,
        };

        try {
            const response = await fetch(`${BASE_URL}${endpoint}`, config);
            const data = await response.json();

            if (!response.ok) {
                if (response.status === 401 && !endpoint.includes('/auth/login')) {
                    this.logout();
                }
                throw new Error(data.detail || 'Something went wrong');
            }

            return data;
        } catch (error) {
            console.error('API Error:', error);
            showToast(error.message, 'error');
            throw error;
        }
    },

    // Auth methods
    async login(email, password) {
        const data = await this.request('/auth/login', {
            method: 'POST',
            body: JSON.stringify({ email, password }),
        });
        localStorage.setItem('token', data.access_token);
        return data;
    },

    async register(userData) {
        return await this.request('/auth/register', {
            method: 'POST',
            body: JSON.stringify(userData),
        });
    },

    async verifyOTP(email, otp_code) {
        return await this.request('/auth/verify-otp', {
            method: 'POST',
            body: JSON.stringify({ email, otp_code }),
        });
    },

    async forgotPassword(email) {
        return await this.request(`/auth/forgot-password?email=${encodeURIComponent(email)}`, {
            method: 'POST',
        });
    },

    async resetPassword(data) {
        return await this.request('/auth/reset-password', {
            method: 'POST',
            body: JSON.stringify(data),
        });
    },

    logout() {
        localStorage.removeItem('token');
        window.location.href = '/login.html';
    },

    // User methods
    async getProfile() {
        return await this.request('/user/me');
    },

    // Core Verification methods
    async verifyNews(text) {
        return await this.request('/news/check', {
            method: 'POST',
            body: JSON.stringify({ text }),
        });
    },

    async verifyProfile(profileData) {
        return await this.request('/profile/check', {
            method: 'POST',
            body: JSON.stringify(profileData),
        });
    },

    async verifyImage(formData) {
        // Image upload uses multipart/form-data
        const token = localStorage.getItem('token');
        const response = await fetch(`${BASE_URL}/image/check`, {
            method: 'POST',
            headers: {
                'Authorization': `Bearer ${token}`
            },
            body: formData
        });
        const data = await response.json();
        if (!response.ok) throw new Error(data.detail || 'Image forensic failed');
        return data;
    }
};

// UI Helpers
function showToast(message, type = 'info') {
    const toast = document.getElementById('toast');
    if (!toast) return;
    toast.textContent = message;
    toast.className = `toast show ${type}`;
    setTimeout(() => { toast.className = 'toast'; }, 3000);
}

// Check auth status on protected pages
function checkAuth() {
    const token = localStorage.getItem('token');
    if (!token && !['/login.html', '/register.html', '/landing.html', '/otp.html', '/forgot-password.html'].includes(window.location.pathname)) {
        window.location.href = '/login.html';
    }
}
