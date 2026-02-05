import React from 'react';
import Box from '@mui/material/Box';
import Container from '@mui/material/Container';
import Typography from '@mui/material/Typography';
import Paper from '@mui/material/Paper';
import Grid from '@mui/material/Grid';
import Alert from '@mui/material/Alert';
import FileUpload from './FileUpload';
import DocumentViewer from './DocumentViewer';

function MainContent({ selectedNotebook, uploadedDocument, onDocumentUpload }) {
  return (
    <Box
      component="main"
      sx={{
        flexGrow: 1,
        p: 3,
        backgroundColor: 'background.default',
        overflow: 'auto',
      }}
    >
      <Container maxWidth="xl">
        {/* Encabezado de bienvenida */}
        <Box sx={{ mb: 4 }}>
          <Typography variant="h4" gutterBottom fontWeight={600}>
            Bienvenido a PDF_IA
          </Typography>
          <Typography variant="body1" color="text.secondary">
            Sistema inteligente para procesar, resumir y organizar documentos PDF
          </Typography>
        </Box>

        {/* Mensaje de selección de notebook */}
        {!selectedNotebook && (
          <Alert severity="info" sx={{ mb: 3 }}>
            Por favor, selecciona un notebook temático en el panel lateral para comenzar
          </Alert>
        )}

        <Grid container spacing={3}>
          {/* Área de subida de documentos */}
          <Grid item xs={12} md={selectedNotebook && uploadedDocument ? 6 : 12}>
            <Paper elevation={2} sx={{ p: 3, mb: 3 }}>
              <Typography variant="h6" gutterBottom fontWeight={600}>
                📄 Subir Documento
              </Typography>
              <Typography variant="body2" color="text.secondary" sx={{ mb: 3 }}>
                Sube un documento PDF para procesarlo con IA
              </Typography>
              <FileUpload 
                onFileUpload={onDocumentUpload}
                selectedNotebook={selectedNotebook}
              />
            </Paper>
          </Grid>

          {/* Área de visualización del documento */}
          {uploadedDocument && (
            <Grid item xs={12} md={6}>
              <DocumentViewer document={uploadedDocument} />
            </Grid>
          )}
        </Grid>

        {/* Información sobre las funcionalidades */}
        {!uploadedDocument && (
          <Grid container spacing={3} sx={{ mt: 2 }}>
            <Grid item xs={12} md={4}>
              <Paper elevation={1} sx={{ p: 3, height: '100%' }}>
                <Typography variant="h6" gutterBottom color="primary" fontWeight={600}>
                  📝 Resúmenes Inteligentes
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  Genera resúmenes automáticos de tus documentos PDF utilizando IA avanzada
                </Typography>
              </Paper>
            </Grid>
            
            <Grid item xs={12} md={4}>
              <Paper elevation={1} sx={{ p: 3, height: '100%' }}>
                <Typography variant="h6" gutterBottom color="success.main" fontWeight={600}>
                  💬 Chat con Documentos
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  Realiza preguntas sobre el contenido de tus documentos y obtén respuestas precisas
                </Typography>
              </Paper>
            </Grid>
            
            <Grid item xs={12} md={4}>
              <Paper elevation={1} sx={{ p: 3, height: '100%' }}>
                <Typography variant="h6" gutterBottom color="warning.main" fontWeight={600}>
                  📚 Organización Temática
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  Organiza tus documentos en notebooks temáticos: Matemáticas, Leyes, Ciencias y más
                </Typography>
              </Paper>
            </Grid>
          </Grid>
        )}
      </Container>
    </Box>
  );
}

export default MainContent;
