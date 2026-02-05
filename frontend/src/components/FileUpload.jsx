import React, { useCallback, useState } from 'react';
import { useDropzone } from 'react-dropzone';
import Box from '@mui/material/Box';
import Paper from '@mui/material/Paper';
import Typography from '@mui/material/Typography';
import CloudUploadIcon from '@mui/icons-material/CloudUpload';
import InsertDriveFileIcon from '@mui/icons-material/InsertDriveFile';
import Button from '@mui/material/Button';
import LinearProgress from '@mui/material/LinearProgress';
import Chip from '@mui/material/Chip';
import Alert from '@mui/material/Alert';
import { uploadDocument } from '../services/api';

function FileUpload({ onFileUpload, selectedNotebook }) {
  const [uploading, setUploading] = useState(false);
  const [selectedFile, setSelectedFile] = useState(null);
  const [error, setError] = useState(null);
  const [uploadProgress, setUploadProgress] = useState(0);

  const onDrop = useCallback((acceptedFiles) => {
    if (acceptedFiles.length > 0) {
      const file = acceptedFiles[0];
      setSelectedFile(file);
      setError(null);
      console.log('📄 Archivo seleccionado:', file.name);
    }
  }, []);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'application/pdf': ['.pdf']
    },
    multiple: false,
    noClick: false,
  });

  const handleUpload = async () => {
    if (!selectedFile) return;
    
    if (!selectedNotebook) {
      setError('Por favor selecciona un notebook antes de subir el archivo');
      return;
    }
    
    setUploading(true);
    setError(null);
    setUploadProgress(0);
    
    try {
      console.log('🚀 Subiendo archivo al backend...');
      
      // Simular progreso
      const progressInterval = setInterval(() => {
        setUploadProgress(prev => Math.min(prev + 10, 90));
      }, 200);
      
      const response = await uploadDocument(selectedFile, selectedNotebook);
      
      clearInterval(progressInterval);
      setUploadProgress(100);
      
      console.log('✅ Archivo subido exitosamente:', response);
      
      // Pasar el documento al componente padre con el formato correcto
      onFileUpload({
        id: response.id,
        name: response.filename,
        filename: response.filename,
        size: response.size_bytes,
        num_pages: response.num_pages,
        notebook: response.notebook,
        upload_date: response.upload_date,
      });
      
      // Limpiar después de 1 segundo
      setTimeout(() => {
        setSelectedFile(null);
        setUploadProgress(0);
      }, 1000);
      
    } catch (err) {
      console.error('❌ Error al subir archivo:', err);
      setError(err.response?.data?.detail || 'Error al subir el archivo. Verifica que el backend esté corriendo.');
      setUploadProgress(0);
    } finally {
      setUploading(false);
    }
  };

  return (
    <Box>
      {error && (
        <Alert severity="error" sx={{ mb: 2 }} onClose={() => setError(null)}>
          {error}
        </Alert>
      )}
      
      <Paper
        elevation={0}
        sx={{
          p: 4,
          border: '2px dashed',
          borderColor: isDragActive ? 'primary.main' : 'grey.300',
          backgroundColor: isDragActive ? 'action.hover' : 'background.paper',
          cursor: 'pointer',
          transition: 'all 0.3s ease',
          '&:hover': {
            borderColor: 'primary.main',
            backgroundColor: 'action.hover',
          },
        }}
      >
        {!selectedFile ? (
        <Box
          {...getRootProps()}
          sx={{
            display: 'flex',
            flexDirection: 'column',
            alignItems: 'center',
            justifyContent: 'center',
            minHeight: 250,
          }}
        >
          <input {...getInputProps()} />
          <CloudUploadIcon 
            sx={{ 
              fontSize: 80, 
              color: isDragActive ? 'primary.main' : 'grey.400',
              mb: 2 
            }} 
          />
          <Typography variant="h6" gutterBottom color="text.primary">
            {isDragActive ? '¡Suelta el archivo aquí!' : 'Arrastra un archivo PDF aquí'}
          </Typography>
          <Typography variant="body2" color="text.secondary">
            o haz clic para seleccionar un archivo
          </Typography>
          {selectedNotebook && (
            <Chip
              label={`Se guardará en: ${selectedNotebook}`}
              color="primary"
              size="small"
              sx={{ mt: 2 }}
            />
          )}
        </Box>
        ) : (
          <Box>
          <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
            <InsertDriveFileIcon sx={{ fontSize: 40, color: 'error.main', mr: 2 }} />
            <Box sx={{ flex: 1 }}>
              <Typography variant="subtitle1" fontWeight={600}>
                {selectedFile.name}
              </Typography>
              <Typography variant="caption" color="text.secondary">
                {(selectedFile.size / 1024 / 1024).toFixed(2)} MB
              </Typography>
            </Box>
          </Box>
          
          {uploading && (
            <Box sx={{ mb: 2 }}>
              <LinearProgress />
              <Typography variant="caption" color="text.secondary" sx={{ mt: 1 }}>
                Procesando documento...
              </Typography>
            </Box>
          )}
          
          <Box sx={{ display: 'flex', gap: 2 }}>
            <Button
              variant="contained"
              onClick={handleUpload}
              disabled={uploading}
              fullWidth
            >
              Procesar Documento
            </Button>
            <Button
              variant="outlined"
              onClick={() => setSelectedFile(null)}
              disabled={uploading}
            >
              Cancelar
            </Button>
          </Box>
        </Box>
        )}
      </Paper>
    </Box>
  );
}

export default FileUpload;
