import cloudscraper,re,json
def find_between(s, start, end):
    try:
        if start in s and end in s:
            return (s.split(start))[1].split(end)[0]
        return ""
    except:
        return ""

s = cloudscraper.create_scraper()

url = "https://www.viadellerose.com/cart/add.js"
data = {
    "id": "50861281345875",
    "quantity": "1"
}


response = s.post(url, data=data)






response = s.get('https://www.viadellerose.com/cart.js')
raw_token = response.json()['token']
token = raw_token.split('?')[0]

print(token)




data = {
    'attributes[products_mobile_grid_mode]': '',
    'attributes[products_desktop_grid_mode]': '',
    'note': '',
    'checkout': '',
}

datalar = s.post('https://www.viadellerose.com/cart', data=data)
response_text2 = datalar.text

x_checkout_one_session_token = re.search(r'name="serialized-sessionToken"\s+content="&quot;([^"]+)&quot;"', response_text2)


session_token = x_checkout_one_session_token.group(1)
print(f"Full session token length: {len(session_token)}")
print(f"Session token: {session_token}")
queue_token = find_between(response_text2, 'queueToken&quot;:&quot;', '&quot;')
print(f"queue_token={queue_token}")
stable_id = find_between(response_text2, 'stableId&quot;:&quot;', '&quot;')
print(f"stable_id={stable_id}")
paymentMethodIdentifier = find_between(response_text2, 'paymentMethodIdentifier&quot;:&quot;', '&quot;')
print(f"paymentMethodIdentifier={paymentMethodIdentifier}")



params = {
    '_r': 'AQABDuZDkhGEqDQhwZwhZGNZfYD4_KnEDpEbRrWcQ8xbpHk',
}

response = s.get(
    f'https://www.viadellerose.com/web-pixels@3c1f2529w4065d210p03530cb8m151179d6/custom/web-pixel-shopify-custom-pixel@0450/sandbox/modern/checkouts/cn/{token}/tr-tr',
    params=params,
)



params = {
    'operationName': 'Proposal',
}

json_data = {
    'variables': {
        'sessionInput': {
            'sessionToken': session_token,
        },
        'queueToken': queue_token,
        'discounts': {
            'lines': [],
            'acceptUnexpectedDiscounts': True,
        },
        'delivery': {
            'deliveryLines': [
                {
                    'destination': {
                        'partialStreetAddress': {
                            'address1': 'steer 62888',
                            'address2': 'ceyhanlı',
                            'city': 'hudson',
                            'countryCode': 'TR',
                            'postalCode': '01010',
                            'firstName': 'exeee',
                            'lastName': 'waysss',
                            'phone': '5386461353',
                            'oneTimeUse': False,
                            'coordinates': {
                                'latitude': 36.9884894,
                                'longitude': 35.3267348,
                            },
                        },
                    },
                    'selectedDeliveryStrategy': {
                        'deliveryStrategyByHandle': {
                            'handle': '325f2c29cef3feb63e04f23afb6f4815-f9e36e326f54a039c70739ea5057dbfe',
                            'customDeliveryRate': False,
                        },
                        'options': {
                            'phone': '5386461353',
                        },
                    },
                    'targetMerchandiseLines': {
                        'lines': [
                            {
                                'stableId': stable_id,
                            },
                        ],
                    },
                    'deliveryMethodTypes': [
                        'SHIPPING',
                    ],
                    'expectedTotalPrice': {
                        'value': {
                            'amount': '95.00',
                            'currencyCode': 'TRY',
                        },
                    },
                    'destinationChanged': False,
                },
            ],
            'noDeliveryRequired': [],
            'useProgressiveRates': False,
            'prefetchShippingRatesStrategy': None,
            'supportsSplitShipping': True,
        },
        'deliveryExpectations': {
            'deliveryExpectationLines': [],
        },
        'merchandise': {
            'merchandiseLines': [
                {
                    'stableId': stable_id,
                    'merchandise': {
                        'productVariantReference': {
                            'id': 'gid://shopify/ProductVariantMerchandise/50861281345875',
                            'variantId': 'gid://shopify/ProductVariant/50861281345875',
                            'properties': [],
                            'sellingPlanId': None,
                            'sellingPlanDigest': None,
                        },
                    },
                    'quantity': {
                        'items': {
                            'value': 1,
                        },
                    },
                    'expectedTotalPrice': {
                        'value': {
                            'amount': '350.00',
                            'currencyCode': 'TRY',
                        },
                    },
                    'lineComponentsSource': None,
                    'lineComponents': [],
                },
            ],
        },
        'memberships': {
            'memberships': [],
        },
        'payment': {
            'totalAmount': {
                'any': True,
            },
            'paymentLines': [
                {
                    'paymentMethod': {
                        'directPaymentMethod': None,
                        'giftCardPaymentMethod': None,
                        'redeemablePaymentMethod': None,
                        'walletPaymentMethod': None,
                        'walletsPlatformPaymentMethod': None,
                        'localPaymentMethod': None,
                        'paymentOnDeliveryMethod': None,
                        'paymentOnDeliveryMethod2': None,
                        'manualPaymentMethod': None,
                        'customPaymentMethod': None,
                        'offsitePaymentMethod': {
                            'name': 'iyzico - Kredi ve Banka Kartları',
                            'paymentMethodIdentifier': paymentMethodIdentifier,
                            'billingAddress': {
                                'streetAddress': {
                                    'address1': 'steer 62888',
                                    'address2': 'ceyhanlı',
                                    'city': 'hudson',
                                    'countryCode': 'TR',
                                    'postalCode': '01010',
                                    'firstName': 'exeee',
                                    'lastName': 'waysss',
                                    'phone': '5386461353',
                                },
                            },
                        },
                        'customOnsitePaymentMethod': None,
                        'deferredPaymentMethod': None,
                        'customerCreditCardPaymentMethod': None,
                        'paypalBillingAgreementPaymentMethod': None,
                        'remotePaymentInstrument': None,
                    },
                    'amount': {
                        'any': True,
                    },
                },
            ],
            'billingAddress': {
                'streetAddress': {
                    'address1': 'steer 62888',
                    'address2': 'ceyhanlı',
                    'city': 'hudson',
                    'countryCode': 'TR',
                    'postalCode': '01010',
                    'firstName': 'exeee',
                    'lastName': 'waysss',
                    'phone': '5386461353',
                },
            },
        },
        'buyerIdentity': {
            'customer': {
                'presentmentCurrency': 'TRY',
                'countryCode': 'TR',
            },
            'email': 'ksksksyhjkslythhks@gmail.com',
            'emailChanged': False,
            'phoneCountryCode': 'TR',
            'marketingConsent': [],
            'shopPayOptInPhone': {
                'number': '5386461353',
                'countryCode': 'TR',
            },
            'rememberMe': False,
        },
        'tip': {
            'tipLines': [],
        },
        'poNumber': None,
        'taxes': {
            'proposedAllocations': None,
            'proposedTotalAmount': None,
            'proposedTotalIncludedAmount': {
                'value': {
                    'amount': '31.82',
                    'currencyCode': 'TRY',
                },
            },
            'proposedMixedStateTotalAmount': None,
            'proposedExemptions': [],
        },
        'note': {
            'message': None,
            'customAttributes': [],
        },
        'localizationExtension': {
            'fields': [],
        },
        'nonNegotiableTerms': None,
        'scriptFingerprint': {
            'signature': None,
            'signatureUuid': None,
            'lineItemScriptChanges': [],
            'paymentScriptChanges': [],
            'shippingScriptChanges': [],
        },
        'optionalDuties': {
            'buyerRefusesDuties': False,
        },
        'cartMetafields': [],
    },
    'operationName': 'Proposal',
    'id': '95a8a140eea7d6e6554cfb57ab3b14e20b2bbdd72a1a8bc180e4a28918f3be8c',
}

response = s.post(
    'https://www.viadellerose.com/checkouts/internal/graphql/persisted',
    params=params,
    json=json_data,
)



params = {
    'operationName': 'SubmitForCompletion',
}

json_data = {
    'variables': {
        'input': {
            'sessionInput': {
                'sessionToken': session_token,
            },
            'queueToken': queue_token,
            'discounts': {
                'lines': [],
                'acceptUnexpectedDiscounts': True,
            },
            'delivery': {
                'deliveryLines': [
                    {
                        'destination': {
                            'streetAddress': {
                                'address1': 'steer 62888',
                                'address2': 'ceyhanlı',
                                'city': 'hudson',
                                'countryCode': 'TR',
                                'postalCode': '01010',
                                'firstName': 'exeee',
                                'lastName': 'waysss',
                                'zoneCode': 'new york',
                                'phone': '5386461353',
                                'oneTimeUse': False,
                            },
                        },
                        'selectedDeliveryStrategy': {
                            'deliveryStrategyByHandle': {
                                'handle': '325f2c29cef3feb63e04f23afb6f4815-f9e36e326f54a039c70739ea5057dbfe',
                                'customDeliveryRate': False,
                            },
                            'options': {
                                'phone': '5386461353',
                            },
                        },
                        'targetMerchandiseLines': {
                            'lines': [
                                {
                                    'stableId': stable_id,
                                },
                            ],
                        },
                        'deliveryMethodTypes': [
                            'SHIPPING',
                        ],
                        'expectedTotalPrice': {
                            'value': {
                                'amount': '95.00',
                                'currencyCode': 'TRY',
                            },
                        },
                        'destinationChanged': True,
                    },
                ],
                'noDeliveryRequired': [],
                'useProgressiveRates': False,
                'prefetchShippingRatesStrategy': None,
                'supportsSplitShipping': True,
            },
            'deliveryExpectations': {
                'deliveryExpectationLines': [],
            },
            'merchandise': {
                'merchandiseLines': [
                    {
                        'stableId': stable_id,
                        'merchandise': {
                            'productVariantReference': {
                                'id': 'gid://shopify/ProductVariantMerchandise/50861281345875',
                                'variantId': 'gid://shopify/ProductVariant/50861281345875',
                                'properties': [],
                                'sellingPlanId': None,
                                'sellingPlanDigest': None,
                            },
                        },
                        'quantity': {
                            'items': {
                                'value': 1,
                            },
                        },
                        'expectedTotalPrice': {
                            'value': {
                                'amount': '350.00',
                                'currencyCode': 'TRY',
                            },
                        },
                        'lineComponentsSource': None,
                        'lineComponents': [],
                    },
                ],
            },
            'memberships': {
                'memberships': [],
            },
            'payment': {
                'totalAmount': {
                    'any': True,
                },
                'paymentLines': [
                    {
                        'paymentMethod': {
                            'directPaymentMethod': None,
                            'giftCardPaymentMethod': None,
                            'redeemablePaymentMethod': None,
                            'walletPaymentMethod': None,
                            'walletsPlatformPaymentMethod': None,
                            'localPaymentMethod': None,
                            'paymentOnDeliveryMethod': None,
                            'paymentOnDeliveryMethod2': None,
                            'manualPaymentMethod': None,
                            'customPaymentMethod': None,
                            'offsitePaymentMethod': {
                                'name': 'iyzico - Kredi ve Banka Kartları',
                                'paymentMethodIdentifier': paymentMethodIdentifier,
                                'billingAddress': {
                                    'streetAddress': {
                                        'address1': 'steer 62888',
                                        'address2': 'ceyhanlı',
                                        'city': 'hudson',
                                        'countryCode': 'TR',
                                        'postalCode': '01010',
                                        'firstName': 'exeee',
                                        'lastName': 'waysss',
                                        'zoneCode': 'new york',
                                        'phone': '5386461353',
                                    },
                                },
                            },
                            'customOnsitePaymentMethod': None,
                            'deferredPaymentMethod': None,
                            'customerCreditCardPaymentMethod': None,
                            'paypalBillingAgreementPaymentMethod': None,
                            'remotePaymentInstrument': None,
                        },
                        'amount': {
                            'value': {
                                'amount': '445',
                                'currencyCode': 'TRY',
                            },
                        },
                    },
                ],
                'billingAddress': {
                    'streetAddress': {
                        'address1': 'steer 62888',
                        'address2': 'ceyhanlı',
                        'city': 'hudson',
                        'countryCode': 'TR',
                        'postalCode': '01010',
                        'firstName': 'exeee',
                        'lastName': 'waysss',
                        'zoneCode': 'new york',
                        'phone': '5386461353',
                    },
                },
            },
            'buyerIdentity': {
                'customer': {
                    'presentmentCurrency': 'TRY',
                    'countryCode': 'TR',
                },
                'email': 'ksksksyhjkslythhks@gmail.com',
                'emailChanged': False,
                'phoneCountryCode': 'TR',
                'marketingConsent': [],
                'shopPayOptInPhone': {
                    'number': '5386461353',
                    'countryCode': 'TR',
                },
                'rememberMe': False,
            },
            'tip': {
                'tipLines': [],
            },
            'taxes': {
                'proposedAllocations': None,
                'proposedTotalAmount': None,
                'proposedTotalIncludedAmount': {
                    'value': {
                        'amount': '31.82',
                        'currencyCode': 'TRY',
                    },
                },
                'proposedMixedStateTotalAmount': None,
                'proposedExemptions': [],
            },
            'note': {
                'message': None,
                'customAttributes': [],
            },
            'localizationExtension': {
                'fields': [],
            },
            'nonNegotiableTerms': None,
            'scriptFingerprint': {
                'signature': None,
                'signatureUuid': None,
                'lineItemScriptChanges': [],
                'paymentScriptChanges': [],
                'shippingScriptChanges': [],
            },
            'optionalDuties': {
                'buyerRefusesDuties': False,
            },
            'cartMetafields': [],
        },
        'attemptToken': token,
        'metafields': [],
        'analytics': {
            'requestUrl': f'https://www.viadellerose.com/checkouts/cn/{token}/tr-tr?_r=AQABDuZDkhGEqDQhwZwhZGNZfYD4_KnEDpEbRrWcQ8xbpHk',
            'pageId': 'a590a801-36DE-4B99-5FEB-D9B833B25682',
        },
    },
    'operationName': 'SubmitForCompletion',
    'id': 'd50b365913d0a33a1d8905bfe5d0ecded1a633cb6636cbed743999cfacefa8cb',
}

response = s.post(
    'https://www.viadellerose.com/checkouts/internal/graphql/persisted',
    params=params,
    json=json_data,
)
receipt = (response.json()['data']['submitForCompletion']['receipt']['id'])

headers = {
    'User-Agent': 'Mozilla/5.0 (Linux; Android 15; 2409BRN2CA Build/AP3A.240905.015.A2) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.7632.120 Mobile Safari/537.36',
    'Accept': 'application/json',
    'sec-ch-ua-platform': '"Android"',
    'x-checkout-web-deploy-stage': 'production',
    'x-checkout-web-server-rendering': 'yes',
    'accept-language': 'tr-TR',
    'sec-ch-ua': '"Not:A-Brand";v="99", "Android WebView";v="145", "Chromium";v="145"',
    'sec-ch-ua-mobile': '?1',
    'shopify-checkout-source': f'id="token", type="cn"',
    'x-checkout-one-session-token': session_token,
    'shopify-checkout-client': 'checkout-web/1.0',
    'x-checkout-web-source-id': token,
    'x-checkout-web-server-handling': 'fast',
    'content-type': 'application/json',
    'x-requested-with': 'mark.via.gp',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-mode': 'cors',
    'sec-fetch-dest': 'empty',
    'referer': f'https://www.viadellerose.com/checkouts/cn/{token}/tr-tr?_r=AQAB3jC-REi3b2fMKrARkbvdei_opwnFI6Tquk21_rjr0gk',
    'priority': 'u=1, i',
}

params = {
    'operationName': 'PollForReceipt',
    'variables': json.dumps({
        'receiptId': receipt,
        'sessionToken': session_token
    }),
    'id': 'baa45c97a49dae99440b5f8a954dfb31b01b7af373f5335204c29849f3397502',
}
import time
print(" bekleniyor")

while True:
    r3 = s.get(
        'https://www.viadellerose.com/checkouts/internal/graphql/persisted',
        params=params,
        headers=headers,
    )
    r3_data = r3.json()
    

    receipt_data = r3_data.get('data', {}).get('receipt', {})
    typename = receipt_data.get('__typename')
    
    print(f"  Durum: {typename}")

    if typename == 'ActionRequiredReceipt':
        checkout_url = receipt_data['action']['url']
        print(f"✅ url {checkout_url}")
        break
    elif typename == 'ProcessedReceipt' or typename == 'ProcessingReceipt':
        # Henüz hazır değil, biraz bekle ve tekrar dene
        time.sleep(1.5)
        continue
    else:
        print(" hata.")
        print(r3_data)
        break
if typename == 'ActionRequiredReceipt':
    checkout_url = receipt_data['action']['url']
    

    payment_id = checkout_url.split('/')[-1]
    
    print(f"✅ ID: {payment_id}")

    headers = {
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'Accept-Language': 'tr-TR,tr;q=0.9,en-US;q=0.8,en;q=0.7',
    'Connection': 'keep-alive',
    'Referer': 'https://www.viadellerose.com/',
    'Sec-Fetch-Dest': 'document',
    'Sec-Fetch-Mode': 'navigate',
    'Sec-Fetch-Site': 'cross-site',
    'Sec-Fetch-User': '?1',
    'Upgrade-Insecure-Requests': '1',
    'User-Agent': 'Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Mobile Safari/537.36',
    'sec-ch-ua': '"Chromium";v="139", "Not;A=Brand";v="99"',
    'sec-ch-ua-mobile': '?1',
    'sec-ch-ua-platform': '"Android"',
}

    response = s.get(
    f'https://api.iyzipay.com/v2/shopify/payment/checkout/retrieve/{payment_id}',
    headers=headers,
)
    iyzico = re.search(r'token:"([^"]+)"', response.text).group(1)
    print(iyzico)
    headers = {
    'Accept': 'application/json',
    'Accept-Language': 'tr-TR,tr;q=0.9,en-US;q=0.8,en;q=0.7',
    'Connection': 'keep-alive',
    'Content-Type': 'application/json',
    'Origin': 'https://api.iyzipay.com',
    'Referer': f'https://api.iyzipay.com/v2/shopify/payment/checkout/retrieve/{payment_id}',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-origin',
    'User-Agent': 'Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Mobile Safari/537.36',
    'X-IYZI-TOKEN': iyzico,
    'sec-ch-ua': '"Chromium";v="139", "Not;A=Brand";v="99"',
    'sec-ch-ua-mobile': '?1',
    'sec-ch-ua-platform': '"Android"',
}

    json_data = {
    'installment': 1,
    'paidPrice': 445,
    'paymentChannel': 'MOBILE_ANDROID',
    'paymentCard': {
        'cardNumber': '5207110007038034',
        'cardHolderName': 'ksksk sksl',
        'expireYear': '28',
        'expireMonth': '02',
        'cvc': '848',
        'registerConsumerCard': False,
        'registerCard': 0,
    },
    'browserFingerprint': {
        'language': 'tr',
        'timezone': -180,
        'hasSessionStorage': True,
        'hasLocalStorage': True,
        'hasIndexedDb': True,
        'hasOpenDb': True,
        'platform': 'false',
        'hasLiedLanguage': False,
        'hasLiedResolution': False,
        'hasLiedOS': False,
        'hasLiedBrowser': False,
        'maxTouchPoints': 0,
        'touchEventSuccess': False,
        'hasTouchStart': False,
        'fingerprintHash': '',
    },
}

    response = s.post(
    'https://api.iyzipay.com/payment/iyzipos/checkoutform/auth/ecom',
    headers=headers,
    json=json_data,
)
    print(response.text)
