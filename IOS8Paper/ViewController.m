#import "ViewController.h"

@interface ViewController ()

@property (nonatomic, strong) UILabel *statusLabel;

@end

@implementation ViewController

- (void)viewDidLoad {
    [super viewDidLoad];

    // ISOLATION BUILD: plain UIKit colors (no Swift dependency).
    self.view.backgroundColor = [UIColor colorWithWhite:0.98 alpha:1.0];
    self.title = @"Paper (Objective-C)";

    self.statusLabel = [[UILabel alloc] init];
    self.statusLabel.translatesAutoresizingMaskIntoConstraints = NO;
    self.statusLabel.text = @"Rendered from Objective-C";
    self.statusLabel.textColor = [UIColor colorWithWhite:0.15 alpha:1.0];
    self.statusLabel.font = [UIFont preferredFontForTextStyle:UIFontTextStyleHeadline];
    [self.view addSubview:self.statusLabel];

    [self.statusLabel.centerXAnchor constraintEqualToAnchor:self.view.centerXAnchor].active = YES;
    [self.statusLabel.centerYAnchor constraintEqualToAnchor:self.view.centerYAnchor].active = YES;
}

@end
