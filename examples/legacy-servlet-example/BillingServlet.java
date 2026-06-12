/**
 * BillingServlet.java — LEGACY CODE (Before ATX Transform)
 * =========================================================
 * This is a representative example of the legacy Java EJB/Servlet pattern
 * that the ATX modernization blueprint targets.
 *
 * After running the ATX blueprint, this file is automatically rewritten
 * into a clean AWS Lambda RequestHandler (see BillingLambda.java).
 *
 * DO NOT deploy this file — it is here for educational purposes only.
 *
 * Run the transform:
 *   atx custom def exec \
 *     --project-path ./examples/legacy-servlet-example \
 *     --strategy-blueprint ./atx_blueprints/modernization-blueprint.atx.yaml \
 *     --execute-pipelines \
 *     --auto-fix-compilation-errors
 */

package com.legacy.billing;

import javax.ejb.Stateless;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Component;

import java.io.IOException;
import java.io.PrintWriter;

/**
 * Legacy billing servlet — processes payment requests via HTTP POST.
 *
 * Problems with this pattern:
 *  - Requires a heavyweight servlet container (Tomcat, JBoss, WebSphere)
 *  - @Stateless EJB annotation couples code to the Java EE container
 *  - Log4j/SLF4J adds unnecessary dependencies in a cloud-native context
 *  - No built-in retry or dead-letter queue support
 *  - Scaling requires managing EC2 instances manually
 */
@Stateless
@Component
public class BillingServlet extends HttpServlet {

    private static final Logger log = LoggerFactory.getLogger(BillingServlet.class);

    /**
     * Processes a billing charge request.
     *
     * ATX Rule "rewrite-lifecycle-methods" targets this exact method signature:
     *   doPost(HttpServletRequest, HttpServletResponse) → handleRequest(APIGatewayProxyRequestEvent, Context)
     */
    @Override
    public void doPost(HttpServletRequest request, HttpServletResponse response) throws IOException {
        log.info("Processing billing request from: {}", request.getRemoteAddr());

        String customerId = request.getParameter("customerId");
        String amount     = request.getParameter("amount");

        if (customerId == null || amount == null) {
            response.setStatus(400);
            PrintWriter out = response.getWriter();
            out.print("{\"error\": \"customerId and amount are required\"}");
            return;
        }

        try {
            // Legacy business logic — charge the customer
            boolean charged = chargeBillingSystem(customerId, Double.parseDouble(amount));

            if (charged) {
                response.setStatus(200);
                PrintWriter out = response.getWriter();
                out.print("{\"status\": \"charged\", \"customerId\": \"" + customerId + "\"}");
            } else {
                response.setStatus(402);
                PrintWriter out = response.getWriter();
                out.print("{\"error\": \"Payment declined\"}");
            }
        } catch (NumberFormatException e) {
            log.error("Invalid amount format: {}", amount);
            response.setStatus(422);
            PrintWriter out = response.getWriter();
            out.print("{\"error\": \"Invalid amount: must be a number\"}");
        }
    }

    /**
     * Stub: would call a legacy billing system over RMI/CORBA in the real app.
     */
    private boolean chargeBillingSystem(String customerId, double amount) {
        // Placeholder — replace with actual billing logic
        return amount > 0 && customerId != null && !customerId.isEmpty();
    }
}
