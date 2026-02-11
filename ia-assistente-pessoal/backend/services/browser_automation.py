import asyncio
from typing import Optional, Dict, List, Any
from datetime import datetime

class BrowserAutomation:
    """Serviço de automação de navegador com Playwright"""
    
    def __init__(self):
        """Inicializar serviço de automação"""
        self.browser = None
        self.page = None
        self.automation_history: List[Dict] = []
    
    async def initialize(self) -> bool:
        """Inicializar navegador"""
        try:
            from playwright.async_api import async_playwright
            
            self.playwright = await async_playwright().start()
            self.browser = await self.playwright.chromium.launch(headless=False)
            self.page = await self.browser.new_page()
            
            self._log_action("initialize", "success", "Navegador inicializado")
            return True
        except Exception as e:
            print(f"Erro ao inicializar navegador: {e}")
            self._log_action("initialize", "error", str(e))
            return False
    
    async def navigate_to(self, url: str) -> bool:
        """Navegar para URL"""
        try:
            if not self.page:
                return False
            
            await self.page.goto(url, wait_until="domcontentloaded")
            self._log_action("navigate", "success", f"Navegou para {url}")
            return True
        except Exception as e:
            print(f"Erro ao navegar: {e}")
            self._log_action("navigate", "error", str(e))
            return False
    
    async def click_element(self, selector: str) -> bool:
        """Clicar em elemento"""
        try:
            if not self.page:
                return False
            
            await self.page.click(selector)
            self._log_action("click", "success", f"Clicou em {selector}")
            return True
        except Exception as e:
            print(f"Erro ao clicar: {e}")
            self._log_action("click", "error", str(e))
            return False
    
    async def fill_form(self, form_data: Dict[str, str]) -> bool:
        """Preencher formulário"""
        try:
            if not self.page:
                return False
            
            for selector, value in form_data.items():
                await self.page.fill(selector, value)
            
            self._log_action("fill_form", "success", "Formulário preenchido")
            return True
        except Exception as e:
            print(f"Erro ao preencher formulário: {e}")
            self._log_action("fill_form", "error", str(e))
            return False
    
    async def extract_text(self, selector: str) -> Optional[str]:
        """Extrair texto de elemento"""
        try:
            if not self.page:
                return None
            
            text = await self.page.text_content(selector)
            self._log_action("extract_text", "success", f"Extraiu texto de {selector}")
            return text
        except Exception as e:
            print(f"Erro ao extrair texto: {e}")
            self._log_action("extract_text", "error", str(e))
            return None
    
    async def extract_all_text(self, selector: str = "body") -> Optional[str]:
        """Extrair todo o texto da página"""
        try:
            if not self.page:
                return None
            
            text = await self.page.text_content(selector)
            self._log_action("extract_all", "success", "Extraiu todo o texto")
            return text
        except Exception as e:
            print(f"Erro ao extrair texto: {e}")
            self._log_action("extract_all", "error", str(e))
            return None
    
    async def take_screenshot(self) -> Optional[str]:
        """Capturar screenshot"""
        try:
            if not self.page:
                return None
            
            filepath = f"data/screenshots/screenshot_{datetime.now().timestamp()}.png"
            await self.page.screenshot(path=filepath)
            self._log_action("screenshot", "success", f"Screenshot salvo em {filepath}")
            return filepath
        except Exception as e:
            print(f"Erro ao capturar screenshot: {e}")
            self._log_action("screenshot", "error", str(e))
            return None
    
    async def wait_for_element(self, selector: str) -> bool:
        """Aguardar elemento aparecer"""
        try:
            if not self.page:
                return False
            
            await self.page.wait_for_selector(selector, timeout=10000)
            self._log_action("wait", "success", f"Elemento {selector} encontrado")
            return True
        except Exception as e:
            print(f"Erro ao aguardar elemento: {e}")
            self._log_action("wait", "error", str(e))
            return False
    
    async def execute_javascript(self, script: str) -> Optional[Any]:
        """Executar JavaScript"""
        try:
            if not self.page:
                return None
            
            result = await self.page.evaluate(script)
            self._log_action("execute_js", "success", "JavaScript executado")
            return result
        except Exception as e:
            print(f"Erro ao executar JavaScript: {e}")
            self._log_action("execute_js", "error", str(e))
            return None
    
    async def login_google(self, email: str, password: str) -> bool:
        """Login automático no Google"""
        try:
            if not self.page:
                return False
            
            # Navegar para Google
            await self.page.goto("https://accounts.google.com/login")
            
            # Preencher email
            await self.page.fill("input[type='email']", email)
            await self.page.click("#identifierNext")
            await self.page.wait_for_timeout(2000)
            
            # Preencher senha
            await self.page.fill("input[type='password']", password)
            await self.page.click("#passwordNext")
            await self.page.wait_for_timeout(3000)
            
            self._log_action("login_google", "success", "Login Google realizado")
            return True
        except Exception as e:
            print(f"Erro ao fazer login: {e}")
            self._log_action("login_google", "error", str(e))
            return False
    
    async def close(self) -> bool:
        """Fechar navegador"""
        try:
            if self.browser:
                await self.browser.close()
            if hasattr(self, 'playwright'):
                await self.playwright.stop()
            
            self.browser = None
            self.page = None
            self._log_action("close", "success", "Navegador fechado")
            return True
        except Exception as e:
            print(f"Erro ao fechar navegador: {e}")
            self._log_action("close", "error", str(e))
            return False
    
    def get_automation_history(self) -> List[Dict]:
        """Obter histórico de automações"""
        return self.automation_history[-50:]  # Últimas 50 ações
    
    def _log_action(self, action: str, status: str, details: str = ""):
        """Registrar ação no histórico"""
        self.automation_history.append({
            "timestamp": datetime.now().isoformat(),
            "action": action,
            "status": status,
            "details": details
        })

# Instância global
browser_automation = BrowserAutomation()

async def run_automation_task(task: str) -> str:
    """Executar tarefa de automação"""
    try:
        # Implementar lógica de tarefas específicas aqui
        return f"Tarefa '{task}' executada"
    except Exception as e:
        return f"Erro ao executar tarefa: {str(e)}"
