import UIKit
import Capacitor
import GameKit

/// El juego ocupa toda la pantalla. Sin barra de estado, y el gesto de «ir a inicio» pide un segundo toque:
/// el swing se hace arrastrando el dedo y, sin esto, un golpe largo cerraría la app.
class JuegoViewController: CAPBridgeViewController {
    override var prefersStatusBarHidden: Bool { true }
    override var preferredScreenEdgesDeferringSystemGestures: UIRectEdge { [.bottom, .top] }

    override func capacitorDidLoad() { bridge?.registerPluginInstance(GameCenterPlugin()) }

    override func viewDidLoad() {
        super.viewDidLoad()
        webView?.scrollView.isScrollEnabled = false
        webView?.scrollView.bounces = false
        webView?.scrollView.pinchGestureRecognizer?.isEnabled = false
        webView?.scrollView.contentInsetAdjustmentBehavior = .never
        webView?.allowsBackForwardNavigationGestures = false
        // la pantalla no se apaga mientras piensas el golpe
        UIApplication.shared.isIdleTimerDisabled = true
    }
}

class SceneDelegate: UIResponder, UIWindowSceneDelegate {
    var window: UIWindow?

    func scene(_ scene: UIScene, willConnectTo session: UISceneSession, options connectionOptions: UIScene.ConnectionOptions) {
        guard let windowScene = scene as? UIWindowScene else { return }

        window = UIWindow(windowScene: windowScene)
        window?.rootViewController = JuegoViewController()
        window?.makeKeyAndVisible()

        SceneDelegateProxy.shared.scene(scene, willConnectTo: session, options: connectionOptions)
    }

    func scene(_ scene: UIScene, openURLContexts URLContexts: Set<UIOpenURLContext>) {
        SceneDelegateProxy.shared.scene(scene, openURLContexts: URLContexts)
    }

    func scene(_ scene: UIScene, continue userActivity: NSUserActivity) {
        SceneDelegateProxy.shared.scene(scene, continue: userActivity)
    }
}

/// Game Center: The Challenge en sus clasificaciones y los trofeos como logros. Lo usa nativo-src.js.
@objc(GameCenterPlugin)
class GameCenterPlugin: CAPPlugin, CAPBridgedPlugin {
    let identifier = "GameCenterPlugin"
    let jsName = "GameCenter"
    let pluginMethods: [CAPPluginMethod] = [
        CAPPluginMethod(name: "entra", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "marca", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "logros", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "abre", returnType: CAPPluginReturnPromise)
    ]
    /// ventana de acceso que ofrece Apple: se guarda y solo se enseña si el jugador toca «Game Center»
    private var acceso: UIViewController?

    @objc func entra(_ call: CAPPluginCall) {
        DispatchQueue.main.async {
            GKLocalPlayer.local.authenticateHandler = { [weak self] ventana, _ in
                self?.acceso = ventana
                self?.notifyListeners("estado", data: ["dentro": GKLocalPlayer.local.isAuthenticated], retainUntilConsumed: true)
            }
            call.resolve()
        }
    }

    @objc func marca(_ call: CAPPluginCall) {
        guard GKLocalPlayer.local.isAuthenticated, let valor = call.getInt("valor") else { return call.resolve() }
        let tablas = (call.getArray("tablas") ?? []).compactMap { $0 as? String }
        GKLeaderboard.submitScore(valor, context: 0, player: GKLocalPlayer.local, leaderboardIDs: tablas) { _ in call.resolve() }
    }

    @objc func logros(_ call: CAPPluginCall) {
        guard GKLocalPlayer.local.isAuthenticated, let lista = call.getObject("lista") else { return call.resolve() }
        let L: [GKAchievement] = lista.compactMap { id, v in
            guard let n = v as? NSNumber else { return nil }
            let a = GKAchievement(identifier: id)
            a.percentComplete = n.doubleValue
            a.showsCompletionBanner = false // el juego ya avisa, y nunca durante el golpe
            return a
        }
        GKAchievement.report(L) { _ in call.resolve() }
    }

    @objc func abre(_ call: CAPPluginCall) {
        DispatchQueue.main.async {
            if GKLocalPlayer.local.isAuthenticated {
                GKAccessPoint.shared.trigger(state: .default) {}
                call.resolve(["ok": true])
            } else if let v = self.acceso {
                self.bridge?.viewController?.present(v, animated: true)
                call.resolve(["ok": true])
            } else {
                call.resolve(["ok": false])
            }
        }
    }
}
