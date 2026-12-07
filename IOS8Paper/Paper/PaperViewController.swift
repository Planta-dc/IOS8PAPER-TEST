import UIKit

/// Swift implementation of the paper-themed root screen.
///
/// It is instantiated from the Objective-C `AppDelegate` through the generated
/// Swift bridging header, demonstrating the Objective-C <-> Swift bridge in
/// both directions.
@objc public class PaperViewController: UIViewController {

    private let cardView: UIView = {
        let view = UIView()
        view.translatesAutoresizingMaskIntoConstraints = false
        view.backgroundColor = .white
        view.layer.cornerRadius = 12
        view.layer.shadowColor = UIColor.black.cgColor
        view.layer.shadowOpacity = 0.15
        view.layer.shadowRadius = 8
        view.layer.shadowOffset = CGSize(width: 0, height: 4)
        return view
    }()

    private let titleLabel: UILabel = {
        let label = UILabel()
        label.translatesAutoresizingMaskIntoConstraints = false
        label.text = "IOS 8 Paper"
        label.font = UIFont.boldSystemFont(ofSize: 34)
        label.textColor = PaperTheme.inkColor()
        return label
    }()

    private let openButton: UIButton = {
        let button = UIButton(type: .system)
        button.translatesAutoresizingMaskIntoConstraints = false
        button.setTitle("Open Objective-C Screen", for: .normal)
        return button
    }()

    override public func viewDidLoad() {
        super.viewDidLoad()

        view.backgroundColor = PaperTheme.paperBackgroundColor()
        title = "IOS8 Paper"

        view.addSubview(cardView)
        cardView.addSubview(titleLabel)
        cardView.addSubview(openButton)

        openButton.addTarget(self, action: #selector(openObjectiveCScreen), for: .touchUpInside)

        NSLayoutConstraint.activate([
            cardView.leadingAnchor.constraint(equalTo: view.leadingAnchor, constant: 24),
            cardView.trailingAnchor.constraint(equalTo: view.trailingAnchor, constant: -24),
            cardView.centerYAnchor.constraint(equalTo: view.centerYAnchor),
            cardView.heightAnchor.constraint(equalToConstant: 220),

            titleLabel.topAnchor.constraint(equalTo: cardView.topAnchor, constant: 32),
            titleLabel.centerXAnchor.constraint(equalTo: cardView.centerXAnchor),

            openButton.topAnchor.constraint(equalTo: titleLabel.bottomAnchor, constant: 32),
            openButton.centerXAnchor.constraint(equalTo: cardView.centerXAnchor)
        ])
    }

    @objc private func openObjectiveCScreen() {
        let viewController = ViewController()
        navigationController?.pushViewController(viewController, animated: true)
    }
}
