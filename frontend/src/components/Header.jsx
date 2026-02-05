import React from 'react';
import AppBar from '@mui/material/AppBar';
import Toolbar from '@mui/material/Toolbar';
import Typography from '@mui/material/Typography';
import Box from '@mui/material/Box';
import PictureAsPdfIcon from '@mui/icons-material/PictureAsPdf';
import Chip from '@mui/material/Chip';

function Header() {
  return (
    <AppBar position="static" elevation={1}>
      <Toolbar>
        <PictureAsPdfIcon sx={{ mr: 2, fontSize: 32 }} />
        <Typography variant="h5" component="div" sx={{ flexGrow: 1, fontWeight: 600 }}>
          PDF_IA
        </Typography>
        <Chip 
          label="Sistema Inteligente de Procesamiento de PDFs" 
          color="secondary" 
          variant="outlined"
          sx={{ 
            color: 'white', 
            borderColor: 'rgba(255,255,255,0.5)',
            fontWeight: 500 
          }}
        />
      </Toolbar>
    </AppBar>
  );
}

export default Header;
