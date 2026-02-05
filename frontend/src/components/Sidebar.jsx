import React from 'react';
import Drawer from '@mui/material/Drawer';
import List from '@mui/material/List';
import ListItem from '@mui/material/ListItem';
import ListItemButton from '@mui/material/ListItemButton';
import ListItemIcon from '@mui/material/ListItemIcon';
import ListItemText from '@mui/material/ListItemText';
import Divider from '@mui/material/Divider';
import Typography from '@mui/material/Typography';
import Box from '@mui/material/Box';
import FunctionsIcon from '@mui/icons-material/Functions';
import GavelIcon from '@mui/icons-material/Gavel';
import ScienceIcon from '@mui/icons-material/Science';
import FolderIcon from '@mui/icons-material/Folder';
import MenuBookIcon from '@mui/icons-material/MenuBook';

const drawerWidth = 280;

// Notebooks temáticos disponibles
const notebooks = [
  { 
    id: 'matematicas', 
    name: 'Matemáticas', 
    icon: <FunctionsIcon />,
    color: '#1976d2',
    description: 'Documentos de matemáticas y cálculo'
  },
  { 
    id: 'leyes', 
    name: 'Leyes', 
    icon: <GavelIcon />,
    color: '#d32f2f',
    description: 'Documentos legales y jurídicos'
  },
  { 
    id: 'ciencias', 
    name: 'Ciencias', 
    icon: <ScienceIcon />,
    color: '#388e3c',
    description: 'Documentos científicos y técnicos'
  },
  { 
    id: 'general', 
    name: 'General', 
    icon: <FolderIcon />,
    color: '#f57c00',
    description: 'Otros documentos'
  },
];

function Sidebar({ selectedNotebook, onNotebookSelect }) {
  return (
    <Drawer
      variant="permanent"
      sx={{
        width: drawerWidth,
        flexShrink: 0,
        '& .MuiDrawer-paper': {
          width: drawerWidth,
          boxSizing: 'border-box',
          position: 'relative',
          borderRight: '1px solid rgba(0, 0, 0, 0.12)',
        },
      }}
    >
      <Box sx={{ p: 2, backgroundColor: '#f5f5f5' }}>
        <Box sx={{ display: 'flex', alignItems: 'center', mb: 1 }}>
          <MenuBookIcon sx={{ mr: 1, color: 'primary.main' }} />
          <Typography variant="h6" sx={{ fontWeight: 600 }}>
            Notebooks Temáticos
          </Typography>
        </Box>
        <Typography variant="caption" color="text.secondary">
          Organiza tus documentos por categoría
        </Typography>
      </Box>
      
      <Divider />
      
      <List sx={{ pt: 2 }}>
        {notebooks.map((notebook) => (
          <ListItem key={notebook.id} disablePadding sx={{ mb: 1, px: 1 }}>
            <ListItemButton
              selected={selectedNotebook === notebook.id}
              onClick={() => onNotebookSelect(notebook.id)}
              sx={{
                borderRadius: 2,
                '&.Mui-selected': {
                  backgroundColor: `${notebook.color}15`,
                  '&:hover': {
                    backgroundColor: `${notebook.color}25`,
                  },
                },
              }}
            >
              <ListItemIcon sx={{ color: notebook.color, minWidth: 40 }}>
                {notebook.icon}
              </ListItemIcon>
              <ListItemText 
                primary={notebook.name}
                secondary={notebook.description}
                primaryTypographyProps={{
                  fontWeight: selectedNotebook === notebook.id ? 600 : 400,
                }}
                secondaryTypographyProps={{
                  variant: 'caption',
                }}
              />
            </ListItemButton>
          </ListItem>
        ))}
      </List>
    </Drawer>
  );
}

export default Sidebar;
