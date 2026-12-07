#import "ViewController.h"
// PaperTheme is a Swift class exposed to Objective-C via @objc.
#import "IOS8Paper-Swift.h"

@interface ViewController ()

@property (nonatomic, strong) UILabel *statusLabel;

@end

@implementation ViewController

- (void)viewDidLoad {
    [super viewDidLoad];

    // Colors come from the Swift PaperTheme class.
    self.view.backgroundColor = [PaperTheme paperBackgroundColor];
    self.title = @"Paper (Objective-C)";

    self.statusLabel = [[UILabel alloc] init];
    self.statusLabel.translatesAutoresizingMaskIntoConstraints = NO;
    self.statusLabel.text = @"Rendered from Objective-C";
    self.statusLabel.textColor = [PaperTheme inkColor];
    self.statusLabel.font = [UIFont preferredFontForTextStyle:UIFontTextStyleHeadline];
    [self.view addSubview:self.statusLabel];

    [self.statusLabel.centerXAnchor constraintEqualToAnchor:self.view.centerXAnchor].active = YES;
    [self.statusLabel.centerYAnchor constraintEqualToAnchor:self.view.centerYAnchor].active = YES;
}

@end
