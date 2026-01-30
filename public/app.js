// LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FCHG
    // Implements AuthController.CHG() per LLD specification
// CHG: CHG-NEWPROJECT-2026-001
    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FLLD
    // REQ: FR-001, FR-002, FR-003, FR-004, FR-005
    // TEST: ITC-ANALYTICS-001, ITC-AUTH-001, ITC-AUTH-002, ITC-AUTH-003, ITC-AUTH-004
    // Implements AuthController.LLD() per LLD specification
// LLD: LLD-AUTHENTICATION-&-AUT-001
    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FNOTES
    // Implements AuthController.NOTES() per LLD specification
// NOTES: Module: Authentication & Authorization Implements Controller per LLD specification
// Modern API Explorer with shadcn/ui patterns
    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FAPIExplorer
    // Implements AuthController.APIExplorer() per LLD specification
class APIExplorer {
        // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fconstructor
        // Implements AuthController.constructor() per LLD specification
    constructor() {
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fconfig
            // Implements AuthController.config() per LLD specification
        this.config = window.APP_CONFIG || { API_BASE_URL: '/api' };
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FinitTabs
            // Implements AuthController.initTabs() per LLD specification
        this.initTabs();
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FinitForms
            // Implements AuthController.initForms() per LLD specification
        this.initForms();
    }
    
        // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FinitTabs
        // Implements AuthController.initTabs() per LLD specification
    initTabs() {
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Ftriggers
            // Implements AuthController.triggers() per LLD specification
        const triggers = document.querySelectorAll('.tabs-trigger');
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FforEach
            // Implements AuthController.forEach() per LLD specification
        triggers.forEach(trigger => {
                // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FaddEventListener
                // Implements AuthController.addEventListener() per LLD specification
            trigger.addEventListener('click', () => {
                // Remove active from all
                    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FforEach
                    // Implements AuthController.forEach() per LLD specification
                triggers.forEach(t => t.classList.remove('active'));
                // Add active to clicked
                    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fadd
                    // Implements AuthController.add() per LLD specification
                trigger.classList.add('active');
                
                // Show/hide content
                    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FtabName
                    // Implements AuthController.tabName() per LLD specification
                const tabName = trigger.dataset.tab;
                    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FquerySelectorAll
                    // Implements AuthController.querySelectorAll() per LLD specification
                document.querySelectorAll('.tab-pane').forEach(content => {
                        // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Ftoggle
                        // Implements AuthController.toggle() per LLD specification
                    content.classList.toggle('active', content.id === tabName);
                        // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Ftoggle
                        // Implements AuthController.toggle() per LLD specification
                    content.classList.toggle('hidden', content.id !== tabName);
                });
                
                // Reinitialize icons
                    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fif
                    // Implements AuthController.if() per LLD specification
                if (typeof lucide !== 'undefined') {
                        // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FcreateIcons
                        // Implements AuthController.createIcons() per LLD specification
                    lucide.createIcons();
                }
            });
        });
    }
    
        // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FinitForms
        // Implements AuthController.initForms() per LLD specification
    initForms() {
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FquerySelectorAll
            // Implements AuthController.querySelectorAll() per LLD specification
        document.querySelectorAll('.endpoint-form').forEach(form => {
                // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FaddEventListener
                // Implements AuthController.addEventListener() per LLD specification
            form.addEventListener('submit', async (e) => {
                    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FpreventDefault
                    // Implements AuthController.preventDefault() per LLD specification
                e.preventDefault();
                    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FhandleSubmit
                    // Implements AuthController.handleSubmit() per LLD specification
                await this.handleSubmit(form);
            });
        });
    }
    
        // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FhandleSubmit
        // Implements AuthController.handleSubmit() per LLD specification
    async handleSubmit(form) {
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fbutton
            // Implements AuthController.button() per LLD specification
        const button = form.querySelector('button[type="submit"]');
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-ForiginalHTML
            // Implements AuthController.originalHTML() per LLD specification
        const originalHTML = button.innerHTML;
        
        // Loading state
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fdisabled
            // Implements AuthController.disabled() per LLD specification
        button.disabled = true;
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FinnerHTML
            // Implements AuthController.innerHTML() per LLD specification
        button.innerHTML = '<i data-lucide="loader-2" class="w-4 h-4 animate-spin"></i> Loading...';
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fif
            // Implements AuthController.if() per LLD specification
        if (typeof lucide !== 'undefined') {
                // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FcreateIcons
                // Implements AuthController.createIcons() per LLD specification
            lucide.createIcons();
        }
        
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Ftry
            // Implements AuthController.try() per LLD specification
        try {
                // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FformData
                // Implements AuthController.formData() per LLD specification
            const formData = new FormData(form);
                // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fmethod
                // Implements AuthController.method() per LLD specification
            const method = form.dataset.endpointMethod || 'GET';
                // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fpath
                // Implements AuthController.path() per LLD specification
            let path = form.dataset.endpointPath || '';
            
            // Process form data
                // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FpathParams
                // Implements AuthController.pathParams() per LLD specification
            const pathParams = {};
                // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FbodyData
                // Implements AuthController.bodyData() per LLD specification
            const bodyData = {};
            
                // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Ffor
                // Implements AuthController.for() per LLD specification
            for (const [key, value] of formData.entries()) {
                    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fif
                    // Implements AuthController.if() per LLD specification
                if (key.startsWith('path_')) {
                        // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FparamName
                        // Implements AuthController.paramName() per LLD specification
                    const paramName = key.replace('path_', '');
                    pathParams[paramName] = value;
                    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fif
                    // Implements AuthController.if() per LLD specification
                } else if (key === 'json_body' && value.trim()) {
                        // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Ftry
                        // Implements AuthController.try() per LLD specification
                    try {
                            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fassign
                            // Implements AuthController.assign() per LLD specification
                        Object.assign(bodyData, JSON.parse(value));
                        // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fcatch
                        // Implements AuthController.catch() per LLD specification
                    } catch (e) {
                            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FError
                            // Implements AuthController.Error() per LLD specification
                        throw new Error('Invalid JSON: ' + e.message);
                    }
                    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fif
                    // Implements AuthController.if() per LLD specification
                } else if (key !== 'csrf_token' && value) {
                    // Handle checkboxes
                        // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fif
                        // Implements AuthController.if() per LLD specification
                    if (form.querySelector(`[name="${key}"][type="checkbox"]`)) {
                            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FquerySelector
                            // Implements AuthController.querySelector() per LLD specification
                        bodyData[key] = form.querySelector(`[name="${key}"]`).checked;
                        // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Felse
                        // Implements AuthController.else() per LLD specification
                    } else {
                        bodyData[key] = value;
                    }
                }
            }
            
            // Replace path parameters
                // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Ffor
                // Implements AuthController.for() per LLD specification
            for (const [param, value] of Object.entries(pathParams)) {
                    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fpath
                    // Implements AuthController.path() per LLD specification
                path = path.replace(`{${param}}`, value).replace(`<${param}>`, value);
            }
            
            // Build URL
                // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Furl
                // Implements AuthController.url() per LLD specification
            const url = `${this.config.API_BASE_URL}${path}`;
            
            // Prepare request
                // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Foptions
                // Implements AuthController.options() per LLD specification
            const options = {
                    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fmethod
                    // Implements AuthController.method() per LLD specification
                method: method.toUpperCase(),
                    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fheaders
                    // Implements AuthController.headers() per LLD specification
                headers: {
                    'Content-Type': 'application/json'
                }
            };
            
            // Add body for POST/PUT/PATCH
                // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fif
                // Implements AuthController.if() per LLD specification
            if (['POST', 'PUT', 'PATCH'].includes(method.toUpperCase()) && Object.keys(bodyData).length > 0) {
                    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fbody
                    // Implements AuthController.body() per LLD specification
                options.body = JSON.stringify(bodyData);
            }
            
                // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fresponse
                // Implements AuthController.response() per LLD specification
            const response = await fetch(url, options);
                // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fdata
                // Implements AuthController.data() per LLD specification
            const data = await response.json().catch(() => ({ 
                    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fstatus
                    // Implements AuthController.status() per LLD specification
                status: response.status, 
                    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FstatusText
                    // Implements AuthController.statusText() per LLD specification
                statusText: response.statusText 
            }));
            
                // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fif
                // Implements AuthController.if() per LLD specification
            if (!response.ok) {
                    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FError
                    // Implements AuthController.Error() per LLD specification
                throw new Error(`HTTP ${response.status}: ${data.error || data.message || response.statusText}`);
            }
            
                // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FdisplayResponse
                // Implements AuthController.displayResponse() per LLD specification
            this.displayResponse(path, method, data);
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fcatch
            // Implements AuthController.catch() per LLD specification
        } catch (error) {
                // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FdisplayResponse
                // Implements AuthController.displayResponse() per LLD specification
            this.displayResponse(path, method, null, error);
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Ffinally
            // Implements AuthController.finally() per LLD specification
        } finally {
                // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fdisabled
                // Implements AuthController.disabled() per LLD specification
            button.disabled = false;
                // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FinnerHTML
                // Implements AuthController.innerHTML() per LLD specification
            button.innerHTML = originalHTML;
                // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fif
                // Implements AuthController.if() per LLD specification
            if (typeof lucide !== 'undefined') {
                    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FcreateIcons
                    // Implements AuthController.createIcons() per LLD specification
                lucide.createIcons();
            }
        }
    }
    
        // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FdisplayResponse
        // Implements AuthController.displayResponse() per LLD specification
    displayResponse(endpoint, method, response, error = null) {
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FresponseEl
            // Implements AuthController.responseEl() per LLD specification
        const responseEl = document.getElementById('response-content');
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Ftimestamp
            // Implements AuthController.timestamp() per LLD specification
        const timestamp = new Date().toISOString();
        
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fif
            // Implements AuthController.if() per LLD specification
        if (error) {
                // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FclassName
                // Implements AuthController.className() per LLD specification
            responseEl.className = 'code-block bg-destructive';
                // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FtextContent
                // Implements AuthController.textContent() per LLD specification
            responseEl.textContent = `[${timestamp}] ${method} ${endpoint}
    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FError
    // Implements AuthController.Error() per LLD specification
Error: ${error.message}
${error.stack || ''}`;
            // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Felse
            // Implements AuthController.else() per LLD specification
        } else {
                // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FclassName
                // Implements AuthController.className() per LLD specification
            responseEl.className = 'code-block';
                // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FtextContent
                // Implements AuthController.textContent() per LLD specification
            responseEl.textContent = `[${timestamp}] ${method} ${endpoint}
    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Fstringify
    // Implements AuthController.stringify() per LLD specification
${JSON.stringify(response, null, 2)}`;
        }
    }
}

// Initialize when DOM is ready
    // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FaddEventListener
    // Implements AuthController.addEventListener() per LLD specification
document.addEventListener('DOMContentLoaded', () => {
        // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-FAPIExplorer
        // Implements AuthController.APIExplorer() per LLD specification
    new APIExplorer();
        // LLD-FUNC: LLD-AUTHENTICATION-&-AUT-001-Flog
        // REQ: FR-002, FR-009
        // TEST: STC-CART-001, STC-CART-002, UTC-Catalog-004, UTC-Order-008
        // Implements AuthController.log() per LLD specification
    console.log('API Explorer initialized with shadcn/ui styling');
});