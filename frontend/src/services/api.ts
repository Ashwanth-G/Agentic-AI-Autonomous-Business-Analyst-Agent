import axios, { AxiosInstance, AxiosError } from 'axios';
import type {
  Overview,
  Product,
  LossProduct,
  RecommendationRequest,
  RecommendationResponse,
  Report,
  ApiError,
} from '@/types';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

class ApiService {
  private client: AxiosInstance;

  constructor() {
    this.client = axios.create({
      baseURL: API_BASE_URL,
      headers: {
        'Content-Type': 'application/json',
      },
      timeout: 30000,
    });

    this.client.interceptors.response.use(
      (response) => response,
      (error: AxiosError) => {
        const data = error.response?.data as { message?: string; detail?: string } | undefined;
        const message = data?.message ?? data?.detail ?? error.message ?? 'An unexpected error occurred';
        const apiError: ApiError = {
          message: typeof message === 'string' ? message : 'An unexpected error occurred',
          status: error.response?.status,
        };
        return Promise.reject(apiError);
      }
    );
  }

  async getOverview(): Promise<Overview> {
    const response = await this.client.get<Overview>('/api/overview');
    return response.data;
  }

  async getProducts(): Promise<Product[]> {
    const response = await this.client.get<Product[]>('/api/products');
    return response.data;
  }

  async getLossProducts(): Promise<LossProduct[]> {
    const response = await this.client.get<LossProduct[]>('/api/loss-products');
    return response.data;
  }

  async getRecommendation(data: RecommendationRequest): Promise<RecommendationResponse> {
    const response = await this.client.post<RecommendationResponse>('/api/recommendation', data);
    return response.data;
  }

  async getReport(): Promise<Report> {
    const response = await this.client.get<Report>('/api/report');
    return response.data;
  }

  async uploadData(files: { sales?: File; costs?: File; products?: File }): Promise<{ message: string; files: string[] }> {
    const form = new FormData();
    if (files.sales) form.append('sales', files.sales);
    if (files.costs) form.append('costs', files.costs);
    if (files.products) form.append('products', files.products);
    const response = await this.client.post<{ message: string; files: string[] }>('/api/upload', form, {
      headers: { 'Content-Type': 'multipart/form-data' },
      timeout: 60000,
    });
    return response.data;
  }
}

export const apiService = new ApiService();
