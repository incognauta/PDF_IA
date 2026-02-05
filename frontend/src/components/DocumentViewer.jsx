import React, { useState, useEffect } from 'react';
import Box from '@mui/material/Box';
import Paper from '@mui/material/Paper';
import Typography from '@mui/material/Typography';
import Tabs from '@mui/material/Tabs';
import Tab from '@mui/material/Tab';
import Card from '@mui/material/Card';
import CardContent from '@mui/material/CardContent';
import Chip from '@mui/material/Chip';
import Divider from '@mui/material/Divider';
import CircularProgress from '@mui/material/CircularProgress';
import TextField from '@mui/material/TextField';
import Button from '@mui/material/Button';
import Alert from '@mui/material/Alert';
import List from '@mui/material/List';
import ListItem from '@mui/material/ListItem';
import ListItemText from '@mui/material/ListItemText';
import SendIcon from '@mui/icons-material/Send';
import SummarizeIcon from '@mui/icons-material/Summarize';
import ChatIcon from '@mui/icons-material/Chat';
import QuizIcon from '@mui/icons-material/Quiz';
import AutoAwesomeIcon from '@mui/icons-material/AutoAwesome';
import { generateSummary, askQuestion, generateStudyQuestions } from '../services/api';

function DocumentViewer({ document }) {
  const [activeTab, setActiveTab] = useState(0);
  const [chatMessage, setChatMessage] = useState('');
  const [chatHistory, setChatHistory] = useState([]);
  
  // Estados para el resumen
  const [summary, setSummary] = useState('');
  const [loadingSummary, setLoadingSummary] = useState(false);
  const [summaryError, setSummaryError] = useState(null);
  
  // Estados para el chat
  const [loadingChat, setLoadingChat] = useState(false);
  const [chatError, setChatError] = useState(null);
  
  // Estados para las preguntas
  const [questions, setQuestions] = useState([]);
  const [loadingQuestions, setLoadingQuestions] = useState(false);
  const [questionsError, setQuestionsError] = useState(null);

  const handleTabChange = (event, newValue) => {
    setActiveTab(newValue);
  };

  // Generar resumen automáticamente cuando se carga el documento
  useEffect(() => {
    if (document && document.id) {
      handleGenerateSummary();
    }
  }, [document?.id]);

  // Función para generar el resumen
  const handleGenerateSummary = async () => {
    setLoadingSummary(true);
    setSummaryError(null);
    
    try {
      const response = await generateSummary(document.id);
      setSummary(response.summary);
    } catch (error) {
      console.error('Error generando resumen:', error);
      setSummaryError(error.response?.data?.detail || 'Error al generar el resumen');
    } finally {
      setLoadingSummary(false);
    }
  };

  // Función para enviar mensajes en el chat
  const handleSendMessage = async () => {
    if (!chatMessage.trim()) return;

    const userMessage = {
      type: 'user',
      message: chatMessage,
      timestamp: new Date()
    };

    setChatHistory(prev => [...prev, userMessage]);
    setChatMessage('');
    setLoadingChat(true);
    setChatError(null);

    try {
      const response = await askQuestion(document.id, chatMessage);
      
      const aiMessage = {
        type: 'ai',
        message: response.answer,
        timestamp: new Date()
      };
      
      setChatHistory(prev => [...prev, aiMessage]);
    } catch (error) {
      console.error('Error en el chat:', error);
      setChatError(error.response?.data?.detail || 'Error al procesar la pregunta');
      
      const errorMessage = {
        type: 'error',
        message: 'Lo siento, hubo un error al procesar tu pregunta. Por favor, intenta de nuevo.',
        timestamp: new Date()
      };
      
      setChatHistory(prev => [...prev, errorMessage]);
    } finally {
      setLoadingChat(false);
    }
  };

  // Función para generar preguntas de estudio
  const handleGenerateQuestions = async () => {
    setLoadingQuestions(true);
    setQuestionsError(null);
    
    try {
      const response = await generateStudyQuestions(document.id, 5);
      setQuestions(response.questions);
    } catch (error) {
      console.error('Error generando preguntas:', error);
      setQuestionsError(error.response?.data?.detail || 'Error al generar preguntas');
    } finally {
      setLoadingQuestions(false);
    }
  };

  // Generar preguntas cuando se cambia a la tab de preguntas
  useEffect(() => {
    if (activeTab === 2 && questions.length === 0 && document?.id) {
      handleGenerateQuestions();
    }
  }, [activeTab]);

  return (
    <Paper elevation={2} sx={{ height: '100%', display: 'flex', flexDirection: 'column' }}>
      {/* Header del documento */}
      <Box sx={{ p: 2, backgroundColor: 'primary.main', color: 'white' }}>
        <Typography variant="h6" fontWeight={600} noWrap>
          {document.name}
        </Typography>
        <Typography variant="caption">
          {(document.size / 1024 / 1024).toFixed(2)} MB • PDF
        </Typography>
      </Box>

      {/* Tabs de navegación */}
      <Tabs 
        value={activeTab} 
        onChange={handleTabChange}
        variant="fullWidth"
        sx={{ borderBottom: 1, borderColor: 'divider' }}
      >
        <Tab 
          icon={<SummarizeIcon />} 
          label="Resumen" 
          iconPosition="start"
        />
        <Tab 
          icon={<ChatIcon />} 
          label="Chat" 
          iconPosition="start"
        />
        <Tab 
          icon={<QuizIcon />} 
          label="Preguntas" 
          iconPosition="start"
        />
      </Tabs>

      {/* Contenido de las tabs */}
      <Box sx={{ flex: 1, overflow: 'auto', p: 2 }}>
        {/* Tab de Resumen */}
        {activeTab === 0 && (
          <Box>
            {summaryError && (
              <Alert severity="error" sx={{ mb: 2 }} onClose={() => setSummaryError(null)}>
                {summaryError}
              </Alert>
            )}
            
            <Card variant="outlined" sx={{ mb: 2 }}>
              <CardContent>
                <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', mb: 2 }}>
                  <Box sx={{ display: 'flex', alignItems: 'center' }}>
                    <SummarizeIcon color="primary" sx={{ mr: 1 }} />
                    <Typography variant="h6" fontWeight={600}>
                      Resumen del Documento
                    </Typography>
                  </Box>
                  <Button
                    size="small"
                    variant="outlined"
                    startIcon={<AutoAwesomeIcon />}
                    onClick={handleGenerateSummary}
                    disabled={loadingSummary}
                  >
                    Regenerar
                  </Button>
                </Box>
                
                {loadingSummary ? (
                  <Box sx={{ textAlign: 'center', py: 4 }}>
                    <CircularProgress size={40} sx={{ mb: 2 }} />
                    <Typography variant="body2" color="text.secondary">
                      Generando resumen inteligente con IA...
                    </Typography>
                    <Typography variant="caption" color="text.secondary" display="block" sx={{ mt: 1 }}>
                      Esto puede tomar unos segundos
                    </Typography>
                  </Box>
                ) : summary ? (
                  <Box>
                    <Typography variant="body1" paragraph sx={{ lineHeight: 1.8 }}>
                      {summary}
                    </Typography>
                    <Divider sx={{ my: 2 }} />
                    <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                      <AutoAwesomeIcon sx={{ fontSize: 16, color: 'primary.main' }} />
                      <Typography variant="caption" color="text.secondary">
                        Generado por IA usando Groq
                      </Typography>
                    </Box>
                  </Box>
                ) : (
                  <Typography variant="body2" color="text.secondary" sx={{ textAlign: 'center', py: 2 }}>
                    No se pudo generar el resumen
                  </Typography>
                )}
              </CardContent>
            </Card>

            <Card variant="outlined">
              <CardContent>
                <Typography variant="subtitle2" fontWeight={600} gutterBottom>
                  Información del Documento
                </Typography>
                <Divider sx={{ my: 1 }} />
                <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 1, mt: 2 }}>
                  <Chip label="PDF" size="small" color="error" />
                  <Chip label={`${(document.size / 1024 / 1024).toFixed(2)} MB`} size="small" />
                  {summary && <Chip label="Resumen generado" size="small" color="success" />}
                </Box>
              </CardContent>
            </Card>
          </Box>
        )}

        {/* Tab de Chat */}
        {activeTab === 1 && (
          <Box sx={{ display: 'flex', flexDirection: 'column', height: '100%' }}>
            {chatError && (
              <Alert severity="error" sx={{ mb: 2 }} onClose={() => setChatError(null)}>
                {chatError}
              </Alert>
            )}
            
            <Card variant="outlined" sx={{ flex: 1, mb: 2, p: 2, overflow: 'auto' }}>
              {chatHistory.length === 0 ? (
                <Box sx={{ textAlign: 'center', py: 4 }}>
                  <ChatIcon sx={{ fontSize: 60, color: 'grey.400', mb: 2 }} />
                  <Typography variant="body1" color="text.secondary" gutterBottom>
                    Haz una pregunta sobre el documento
                  </Typography>
                  <Typography variant="caption" color="text.secondary">
                    La IA responderá basándose en el contenido del PDF
                  </Typography>
                </Box>
              ) : (
                chatHistory.map((msg, index) => (
                  <Box
                    key={index}
                    sx={{
                      mb: 2,
                      p: 2,
                      backgroundColor: 
                        msg.type === 'user' ? 'primary.light' : 
                        msg.type === 'error' ? 'error.light' : 
                        'grey.100',
                      borderRadius: 2,
                      color: msg.type === 'user' ? 'white' : 'text.primary',
                    }}
                  >
                    <Typography variant="caption" fontWeight={600} display="block" sx={{ mb: 0.5, opacity: 0.8 }}>
                      {msg.type === 'user' ? 'Tú' : msg.type === 'error' ? 'Error' : 'IA'}
                    </Typography>
                    <Typography variant="body2" sx={{ lineHeight: 1.6 }}>
                      {msg.message}
                    </Typography>
                  </Box>
                ))
              )}
              
              {loadingChat && (
                <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, p: 2, backgroundColor: 'grey.100', borderRadius: 2 }}>
                  <CircularProgress size={20} />
                  <Typography variant="body2" color="text.secondary">
                    La IA está pensando...
                  </Typography>
                </Box>
              )}
            </Card>

            <Box sx={{ display: 'flex', gap: 1 }}>
              <TextField
                fullWidth
                size="small"
                placeholder="Escribe tu pregunta..."
                value={chatMessage}
                onChange={(e) => setChatMessage(e.target.value)}
                onKeyPress={(e) => e.key === 'Enter' && !loadingChat && handleSendMessage()}
                disabled={loadingChat}
              />
              <Button
                variant="contained"
                onClick={handleSendMessage}
                disabled={!chatMessage.trim() || loadingChat}
                endIcon={<SendIcon />}
              >
                Enviar
              </Button>
            </Box>
          </Box>
        )}

        {/* Tab de Preguntas de Estudio */}
        {activeTab === 2 && (
          <Box>
            {questionsError && (
              <Alert severity="error" sx={{ mb: 2 }} onClose={() => setQuestionsError(null)}>
                {questionsError}
              </Alert>
            )}
            
            <Card variant="outlined">
              <CardContent>
                <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', mb: 2 }}>
                  <Box sx={{ display: 'flex', alignItems: 'center' }}>
                    <QuizIcon color="warning" sx={{ mr: 1 }} />
                    <Typography variant="h6" fontWeight={600}>
                      Preguntas de Estudio
                    </Typography>
                  </Box>
                  <Button
                    size="small"
                    variant="outlined"
                    startIcon={<AutoAwesomeIcon />}
                    onClick={handleGenerateQuestions}
                    disabled={loadingQuestions}
                  >
                    Regenerar
                  </Button>
                </Box>
                
                {loadingQuestions ? (
                  <Box sx={{ textAlign: 'center', py: 4 }}>
                    <CircularProgress size={40} sx={{ mb: 2 }} />
                    <Typography variant="body2" color="text.secondary">
                      Generando preguntas de estudio...
                    </Typography>
                  </Box>
                ) : questions.length > 0 ? (
                  <Box>
                    <Typography variant="body2" color="text.secondary" sx={{ mb: 2 }}>
                      Usa estas preguntas para evaluar tu comprensión del documento:
                    </Typography>
                    <List>
                      {questions.map((question, index) => (
                        <ListItem
                          key={index}
                          sx={{
                            backgroundColor: 'background.paper',
                            border: 1,
                            borderColor: 'divider',
                            borderRadius: 1,
                            mb: 1,
                            '&:hover': {
                              backgroundColor: 'action.hover',
                            },
                          }}
                        >
                          <ListItemText
                            primary={question}
                            primaryTypographyProps={{
                              variant: 'body2',
                              fontWeight: 500,
                            }}
                          />
                        </ListItem>
                      ))}
                    </List>
                    <Divider sx={{ my: 2 }} />
                    <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                      <AutoAwesomeIcon sx={{ fontSize: 16, color: 'warning.main' }} />
                      <Typography variant="caption" color="text.secondary">
                        Generado por IA - {questions.length} pregunta{questions.length > 1 ? 's' : ''}
                      </Typography>
                    </Box>
                  </Box>
                ) : (
                  <Typography variant="body2" color="text.secondary" sx={{ textAlign: 'center', py: 2 }}>
                    No se pudieron generar preguntas
                  </Typography>
                )}
              </CardContent>
            </Card>
          </Box>
        )}
      </Box>
    </Paper>
  );
}

export default DocumentViewer;
