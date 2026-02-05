import React from 'react';
import { ThemeProvider, createTheme } from '@mui/material/styles';
import CssBaseline from '@mui/material/CssBaseline';
import Button from '@mui/material/Button';
import Box from '@mui/material/Box';
import Typography from '@mui/material/Typography';

const theme = createTheme({
  palette: {
    primary: {
      main: '#1976d2',
    },
  },
});

function TestMUI() {
  return (
    <ThemeProvider theme={theme}>
      <CssBaseline />
      <Box sx={{ p: 4 }}>
        <Typography variant="h3" color="primary" gutterBottom>
          ✅ Material-UI funciona!
        </Typography>
        <Button variant="contained" color="primary">
          Botón de prueba
        </Button>
      </Box>
    </ThemeProvider>
  );
}

export default TestMUI;
