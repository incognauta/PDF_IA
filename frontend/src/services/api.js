import axios from 'axios';

// URL base del backend FastAPI
const API_BASE_URL = 'http://127.0.0.1:8001/api/v1';

// Instancia de axios con configuración predeterminada
const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 120000, // 120 segundos (2 minutos) para IA
});

// Interceptor para logging de requests (útil para debugging)
apiClient.interceptors.request.use(
  (config) => {
    console.log(`[API Request] ${config.method.toUpperCase()} ${config.url}`);
    return config;
  },
  (error) => {
    console.error('[API Request Error]', error);
    return Promise.reject(error);
  }
);

// Interceptor para logging de responses
apiClient.interceptors.response.use(
  (response) => {
    console.log(`[API Response] ${response.status} ${response.config.url}`);
    return response;
  },
  (error) => {
    console.error('[API Response Error]', error.response?.data || error.message);
    return Promise.reject(error);
  }
);

// ============================================
// FUNCIONES DE LA API
// ============================================

/**
 * Sube un archivo PDF al servidor
 * @param {File} file - Archivo PDF a subir
 * @param {string} notebook - Notebook temático donde guardar (matematicas, leyes, ciencias, general)
 * @returns {Promise} - Respuesta del servidor con ID del documento
 */
export const uploadDocument = async (file, notebook = 'general') => {
  const formData = new FormData();
  formData.append('file', file);
  formData.append('notebook', notebook);

  const response = await apiClient.post('/documents/upload', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });

  return response.data;
};

/**
 * Obtiene la lista de documentos
 * @param {string} notebook - Filtrar por notebook (opcional)
 * @returns {Promise} - Lista de documentos
 */
export const getDocuments = async (notebook = null) => {
  const params = notebook ? { notebook } : {};
  const response = await apiClient.get('/documents/', { params });
  return response.data;
};

/**
 * Obtiene información de un documento específico
 * @param {string} documentId - ID del documento
 * @returns {Promise} - Información del documento
 */
export const getDocument = async (documentId) => {
  const response = await apiClient.get(`/documents/${documentId}`);
  return response.data;
};

/**
 * Genera un resumen del documento
 * @param {string} documentId - ID del documento
 * @returns {Promise} - Resumen generado
 */
export const generateSummary = async (documentId) => {
  const response = await apiClient.post('/summaries/generate', {
    document_id: documentId,
  });
  return response.data;
};

/**
 * Obtiene el resumen de un documento
 * @param {string} documentId - ID del documento
 * @returns {Promise} - Resumen del documento
 */
export const getSummary = async (documentId) => {
  const response = await apiClient.get(`/summaries/${documentId}`);
  return response.data;
};

/**
 * Envía una pregunta sobre un documento (chat)
 * @param {string} documentId - ID del documento
 * @param {string} question - Pregunta del usuario
 * @returns {Promise} - Respuesta de la IA
 */
export const askQuestion = async (documentId, question) => {
  const response = await apiClient.post('/chat/', {
    document_id: documentId,
    question: question,
  });
  return response.data;
};

/**
 * Genera preguntas de estudio para un documento
 * @param {string} documentId - ID del documento
 * @param {number} numQuestions - Número de preguntas a generar (por defecto 5)
 * @returns {Promise} - Lista de preguntas generadas
 */
export const generateStudyQuestions = async (documentId, numQuestions = 5) => {
  const response = await apiClient.post('/chat/study-questions', null, {
    params: {
      document_id: documentId,
      num_questions: numQuestions,
    },
  });
  return response.data;
};

/**
 * Obtiene la lista de notebooks disponibles
 * @returns {Promise} - Lista de notebooks
 */
export const getNotebooks = async () => {
  const response = await apiClient.get('/notebooks/');
  return response.data;
};

/**
 * Obtiene documentos de un notebook específico
 * @param {string} notebookId - ID del notebook
 * @returns {Promise} - Documentos del notebook
 */
export const getNotebookDocuments = async (notebookId) => {
  const response = await apiClient.get(`/notebooks/${notebookId}`);
  return response.data;
};

/**
 * Verifica el estado del servidor
 * @returns {Promise} - Estado del servidor
 */
export const checkHealth = async () => {
  const response = await apiClient.get('/health');
  return response.data;
};

export default apiClient;
