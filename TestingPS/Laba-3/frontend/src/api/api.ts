import axios from "axios";

const api = axios.create({ baseURL: "/api" });
api.interceptors.request.use((config) => {
  const token = localStorage.getItem("token");
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

interface Credentials { email: string; password: string; }
interface Registration extends Credentials { fullName: string; }
export const signup = (data: Registration) => api.post("/users/register", data);
export const login = (data: Credentials) => api.post("/users/login", data);
export const getProducts = () => api.get("/products");
export const getProductById = (id: string) => api.get(`/products/${id}`);
export const addToCart = (data: object) => api.post("/cart/add", data);
export const getCartItems = () => api.get("/cart");
export const deleteCartItem = (id: string) => api.delete(`/cart/remove/${id}`);
export const createOrder = (data: object) => api.post("/orders/create", data);
export const getOrder = () => api.get("/orders/get");
export default api;
