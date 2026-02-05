import React, { useState } from 'react';
import { ThemeProvider, createTheme } from '@mui/material/styles';
import CssBaseline from '@mui/material/CssBaseline';
import Box from '@mui/material/Box';
import Header from './components/Header.jsx';
import Sidebar from './components/Sidebar.jsx';
import MainContent from './components/MainContent.jsx';

// Tema personalizado para la aplicación
const theme = createTheme({
  palette: {
    primary: {
      main: '#1976d2',
      dark: '#115293',
    },
    secondary: {
      main: '#dc004e',
    },
    background: {
      default: '#f5f5f5',
      paper: '#ffffff',
    },
  },
  typography: {
    fontFamily: '"Roboto", "Helvetica", "Arial", sans-serif',
    h4: {
      fontWeight: 600,
    },
  },
});

function App() {
  const [selectedNotebook, setSelectedNotebook] = useState(null);
  const [uploadedDocument, setUploadedDocument] = useState(null);

  return (
    <ThemeProvider theme={theme}>
      <CssBaseline />
      <Box sx={{ display: 'flex', flexDirection: 'column', height: '100vh' }}>
        {/* Header superior */}
        <Header />
        
        {/* Contenido principal con sidebar */}
        <Box sx={{ display: 'flex', flex: 1, overflow: 'hidden' }}>
          {/* Sidebar lateral */}
          <Sidebar 
            selectedNotebook={selectedNotebook}
            onNotebookSelect={setSelectedNotebook}
          />
          
          {/* Área de contenido principal */}
          <MainContent 
            selectedNotebook={selectedNotebook}
            uploadedDocument={uploadedDocument}
            onDocumentUpload={setUploadedDocument}
          />
        </Box>
      </Box>
    </ThemeProvider>
  );
}

export default App;
