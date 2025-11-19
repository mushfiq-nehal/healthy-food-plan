import api from './api';

export const inventoryService = {
  getAll: async (filters = {}) => {
    const params = new URLSearchParams(filters);
    const response = await api.get(`/inventory?${params}`);
    return response.data;
  },

  getSummary: async () => {
    const response = await api.get('/inventory/summary');
    return response.data;
  },

  create: async (data) => {
    const response = await api.post('/inventory', data);
    return response.data;
  },

  update: async (id, data) => {
    const response = await api.put(`/inventory/${id}`, data);
    return response.data;
  },

  delete: async (id) => {
    const response = await api.delete(`/inventory/${id}`);
    return response.data;
  },
};

export const consumptionService = {
  getAll: async (filters = {}) => {
    const params = new URLSearchParams(filters);
    const response = await api.get(`/consumption?${params}`);
    return response.data;
  },

  getSummary: async (days = 30) => {
    const response = await api.get(`/consumption/summary?days=${days}`);
    return response.data;
  },

  create: async (data) => {
    const response = await api.post('/consumption', data);
    return response.data;
  },
};

export const foodItemsService = {
  getAll: async (filters = {}) => {
    const params = new URLSearchParams(filters);
    const response = await api.get(`/food-items?${params}`);
    return response.data;
  },

  getById: async (id) => {
    const response = await api.get(`/food-items/${id}`);
    return response.data;
  },
};

export const resourcesService = {
  getAll: async (filters = {}) => {
    const params = new URLSearchParams(filters);
    const response = await api.get(`/resources?${params}`);
    return response.data;
  },

  getById: async (id) => {
    const response = await api.get(`/resources/${id}`);
    return response.data;
  },
};

export const recommendationsService = {
  get: async () => {
    const response = await api.get('/recommendations');
    return response.data;
  },
};

export const notificationsService = {
  getAll: async (unreadOnly = false) => {
    const response = await api.get(`/notifications?unread_only=${unreadOnly}`);
    return response.data;
  },

  getUnreadCount: async () => {
    const response = await api.get('/notifications/unread-count');
    return response.data;
  },

  markAsRead: async (id) => {
    const response = await api.put(`/notifications/${id}/read`);
    return response.data;
  },

  markAllAsRead: async () => {
    const response = await api.put('/notifications/read-all');
    return response.data;
  },
};

export const goalsService = {
  getAll: async (activeOnly = false) => {
    const response = await api.get(`/goals?active_only=${activeOnly}`);
    return response.data;
  },

  create: async (data) => {
    const response = await api.post('/goals', data);
    return response.data;
  },

  update: async (id, data) => {
    const response = await api.put(`/goals/${id}`, data);
    return response.data;
  },

  delete: async (id) => {
    const response = await api.delete(`/goals/${id}`);
    return response.data;
  },
};

export const mealPlansService = {
  getAll: async (filters = {}) => {
    const params = new URLSearchParams(filters);
    const response = await api.get(`/meal-plans?${params}`);
    return response.data;
  },

  getSuggestions: async () => {
    const response = await api.get('/meal-plans/suggestions');
    return response.data;
  },

  create: async (data) => {
    const response = await api.post('/meal-plans', data);
    return response.data;
  },

  delete: async (id) => {
    const response = await api.delete(`/meal-plans/${id}`);
    return response.data;
  },
};

export const householdService = {
  getMembers: async () => {
    const response = await api.get('/household/members');
    return response.data;
  },

  createHousehold: async () => {
    const response = await api.post('/household/create');
    return response.data;
  },

  joinHousehold: async (householdId) => {
    const response = await api.post(`/household/join/${householdId}`);
    return response.data;
  },

  leaveHousehold: async () => {
    const response = await api.post('/household/leave');
    return response.data;
  },

  getSharedInventory: async () => {
    const response = await api.get('/household/shared-inventory');
    return response.data;
  },
};

export const analyticsService = {
  getDashboard: async (days = 30) => {
    const response = await api.get(`/analytics/dashboard?days=${days}`);
    return response.data;
  },

  getWasteReduction: async () => {
    const response = await api.get('/analytics/waste-reduction');
    return response.data;
  },
};

export const userService = {
  getProfile: async () => {
    const response = await api.get('/users/profile');
    return response.data;
  },

  updateProfile: async (data) => {
    const response = await api.put('/users/profile', data);
    return response.data;
  },
};
