---
title: Mỗi lần một công tắc
form: 2
quote: "Có hai giây thôi, nhưng đúng là đến lượt tôi. Mà tôi thì vốn nhanh chân."
by: "Thuyền trưởng tàu số 7, trong sổ góp ý"
---

Riêng ngày thứ hai tuần trước, cuốn sổ góp ý ở bến phà đã kín thêm sáu trang. Cả sáu trang đều phàn nàn về ba ngọn đèn, mà ba ngọn đèn ấy do bác thợ mộc Nolbren làm.

Ba ngọn đèn đứng thành hàng trên mái Phố Thách Đố, để tàu nào cũng nhìn thấy. Ở bến có tám con tàu, đánh số từ $0$ đến $7$. Tàu đi lần lượt theo số, và sau tàu $7$ lại đến tàu $0$. Nhìn đèn thì biết đang đến lượt ai. Mỗi đèn hoặc tối hoặc sáng, và có một công tắc riêng. Ta viết $0$ cho đèn tối, $1$ cho đèn sáng, nên $011$ nghĩa là đèn bên trái tối, hai đèn kia sáng. Đèn thứ nhất có hai khả năng, đèn thứ nhì và đèn thứ ba cũng vậy. Thế là có $2\cdot2\cdot2=8$ hình, vừa đủ mỗi tàu một hình.

![Hình 1. Bác Nolbren bên ba công tắc. Đèn đang hiện hình 011, đó là hình của tàu 3.](figs/01-vi.svg)

Lúc đầu bác Nolbren chia hình cho các tàu theo đúng thứ tự đếm bằng hai chữ số $0$ và $1$.

| Tàu | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Hình | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
| Số công tắc phải gạt để gọi tàu sau | 1 | 2 | 1 | 3 | 1 | 2 | 1 | 3 |

Hôm thứ hai, tàu 3 vừa rời bến. Muốn gọi tàu 4, bác Nolbren phải đi từ $011$ sang $100$, mà ở đó cả ba đèn đều đổi. Bác chỉ gạt công tắc bằng một tay, vì tay kia phải vịn thang. Bác gạt công tắc trái, rồi công tắc giữa, rồi công tắc phải, và giữa chừng đèn hiện thêm hai hình nữa: $111$ và $101$. Thuyền trưởng tàu 7 và thuyền trưởng tàu 5 thì đã chờ giây phút ấy từ sáng.

![Hình 2. Đường từ tàu 3 sang tàu 4. Giữa chừng, đèn gọi nhầm tàu 7 và tàu 5.](figs/02-vi.svg)

Không ai bị thương, nhưng ba con tàu gặp nhau ở cửa bến vốn chỉ đủ chỗ cho một tàu, và có một chiếc xô rơi xuống nước.

::: {.verse}
**Ba con tàu một cửa bến**

| Đèn kêu tàu bốn ra khơi,
| Giữa chừng lỡ miệng gọi mời bảy, năm.
| Ba ông thuyền trưởng hằm hằm,
| Kẹt chung một cửa, cãi ầm bến sông.
| Chiếc xô rơi tõm giữa dòng,
| Ba ông vẫn cãi, xô không trở về.
:::

"Bác cần một thứ tự khác cho các hình," bác Nolbren nói. "Tàu nào nhận hình nào cũng được." Bác muốn thế này. Mỗi hình trong tám hình xuất hiện đúng một lần. Từ hình này sang hình sau chỉ gạt một công tắc. Và từ hình cuối, gạt một công tắc phải về lại hình đầu, vì sau con tàu thứ tám mọi việc lại bắt đầu từ đầu.

Bạn cứ thử trước đi, rồi hãy xem họ làm. Hãy xếp ba đồng xu thành hàng, mặt ngửa là đèn sáng, mặt sấp là đèn tối, và ghi lại từng hình đã gặp.

## Bảy bước đều đúng

Oliver lấy ba đồng xu, mỗi lần lật một đồng, sao cho lần nào cũng ra một hình chưa gặp. Danh sách của cậu là

$$000,\ 001,\ 011,\ 010,\ 110,\ 100,\ 101,\ 111.$$

Đủ cả tám hình, không hình nào lặp lại, và mỗi bước lật một đồng xu. Rồi cậu muốn quay về hình đầu. Từ $111$ về $000$ phải lật cả ba đồng, và ba con tàu sẽ lại gặp nhau, chỉ là vào một giờ khác.

![Hình 3. Danh sách của Oliver xếp thành vòng. Bảy bước chỉ gạt một công tắc. Bước từ hình cuối về hình đầu phải gạt ba.](figs/03-vi.svg)

Với ba đồng xu thì cứ thử tiếp cũng được, và sau một lúc sẽ gặp một thứ tự khép kín. Nhưng trên bàn thợ còn một đơn đặt hàng nữa của phòng quản lý bến cảng. Họ muốn đúng thứ ấy cho mười ngọn đèn. Mười đèn có $1024$ hình, ai nhầm ở hình thứ một nghìn thì làm lại từ đầu. Phải tìm một cách không trông vào may rủi.

Gặp một việc có thể làm to làm nhỏ, ta nên hỏi: trong việc to có sẵn một việc nhỏ cùng loại không?

## Tấm ván có bản lề

Một ngọn đèn thì chẳng có gì khó. Danh sách là $0,1$, gạt công tắc một lần là sang, gạt lần nữa là về.

Giờ đến hai đèn. Bác Nolbren lấy một tấm ván gập được như quyển sách, bản lề nằm ngang ở giữa. Nửa trên, bác dùng sơn ướt vẽ danh sách của một đèn, hình này dưới hình kia: tối, sáng. Rồi bác gập ván lại và mở ra. Sơn đã in xuống nửa dưới, và bản in lộn ngược từ dưới lên: sáng, tối. Bây giờ bác vẽ thêm vào bên trái mỗi dòng một đèn mới, tối ở phía trên bản lề, sáng ở phía dưới. Bác đọc từ trên xuống: $00$, $01$, $11$, $10$.

Để tiện nói về các công tắc, Alice đặt cho mỗi cái một chữ. Công tắc của đèn ngoài cùng bên phải là $a$, kế nó về bên trái là $b$, và mỗi đèn mới thêm vào bên trái mang chữ tiếp theo. Vậy muốn đi hết danh sách mới thì gạt $a$, rồi $b$, rồi $a$, và gạt $b$ lần nữa để về lại hình đầu.

![Hình 4. Từ một đèn lên hai đèn. Danh sách vẽ phía trên bản lề, gập lại thì in ngược xuống phía dưới, còn đèn mới bên trái tối ở trên và sáng ở dưới. Chữ cái giữa hai dòng cho biết công tắc được gạt ở đó.](figs/04-vi.svg)

Bác rửa cọ và làm lại y như thế. Phía trên bản lề là danh sách hai đèn vừa xong, phía dưới là bản in của danh sách ấy, và bên trái là đèn mới, trên tối dưới sáng.

$$000,\ 001,\ 011,\ 010\mid110,\ 111,\ 101,\ 100$$

![Hình 5. Từ hai đèn lên ba đèn. Chữ cái giữa hai dòng cho biết công tắc được gạt ở đó.](figs/05-vi.svg)

Danh sách này có đúng không? Alice xem nó như người ta xem một món đồ mộc: cô bé xem các chỗ nối. Lần này đèn mới mang chữ $c$.

| Chỗ nối | Công tắc được gạt | Vì sao |
|---|---|---|
| Phía trên bản lề | một công tắc cũ | $c$ vẫn tối, còn danh sách hai đèn đã đúng sẵn |
| Phía dưới bản lề | một công tắc cũ | $c$ vẫn sáng. Bước nào đi xuôi gạt một công tắc thì đi ngược cũng gạt một công tắc |
| Qua bản lề | chỉ $c$ | Hai dòng sát bản lề là bản in của nhau |
| Từ dòng cuối về dòng đầu | chỉ $c$ | Dòng cuối là bản in của dòng đầu |

Cũng không thiếu hình nào, không hình nào lặp lại. Mỗi hình của hai đèn cũ có mặt một lần ở phía trên bản lề và một lần ở phía dưới. Ở trên thì $c$ tối, ở dưới thì $c$ sáng, nên hai hình ấy khác nhau, và gộp lại là đủ $2\cdot4=8$ hình.

Giờ tàu 3 mang hình $010$, tàu 4 mang hình $110$, và giữa hai tàu chỉ phải gạt một công tắc. Một danh sách như vậy gọi là **mã Gray**.

## Mười đèn mà không cần đọc danh sách

Phần kiểm tra của Alice có phải chỉ đúng cho ba đèn không? Hãy đọc lại, và chỗ nào viết "hai đèn" thì đọc là "các đèn cũ". Dòng nào cũng vẫn đúng. Cô bé chỉ dùng một điều: danh sách của các đèn cũ đã đúng. Vậy ai có danh sách đúng cho ba đèn thì cũng với cọ ấy, bản lề ấy, sẽ có danh sách đúng cho bốn đèn, rồi cho năm đèn, và cứ tiếp tục.

![Hình 6. Danh sách của bốn đèn, đọc từ trái sang phải. Mỗi cột là một hình, bên dưới là công tắc phải gạt để sang hình sau.](figs/06-vi.svg)

| Số đèn | 1 | 2 | 3 | 4 | ... | 10 |
|---|---:|---:|---:|---:|---|---:|
| Số dòng của danh sách | 2 | 4 | 8 | 16 | ... | 1024 |

Mỗi lần gập ván, số dòng tăng gấp đôi, và sau chín lần gập, tấm ván cho phòng quản lý bến cảng có $1024$ dòng. Không ai phải dò hết ngần ấy dòng mới biết là đúng. Danh sách của một đèn thì đúng, và từ một danh sách đúng luôn ra danh sách đúng tiếp theo. Cách chứng minh có một trường hợp đầu và một bước đi từ mỗi trường hợp sang trường hợp sau như thế gọi là **quy nạp**. Trường hợp đầu là bước cơ sở, bước đi tiếp là bước quy nạp. Ở đây quy nạp còn làm thêm một việc nữa: bước quy nạp cũng là lời chỉ dẫn cho người thợ. Vẽ, gập, thêm một đèn.

Hãy nhìn các chữ cái trong Hình 6. Chữ $a$ cứ cách một chỗ lại có, còn chữ $d$ chỉ có hai lần. Công tắc của đèn mới nhất chỉ được gạt ở bản lề và ở cuối danh sách, còn giữa hai chỗ ấy danh sách cũ chạy một lượt xuôi và một lượt ngược.

Mã Gray còn hợp với một bánh xe cần báo xem mình đã quay tới đâu. Hãy sơn các hình lên tám múi của bánh xe, mỗi đèn một vòng: vòng trong cho $c$, vòng giữa cho $b$, vòng ngoài cho $a$. Cạnh bánh xe có một cái cần đứng yên. Trên mỗi vòng, cần có một đầu dò, đầu dò chạm chỗ có màu thì đèn của nó sáng. Nếu bánh xe dừng lại mà cần nằm đúng giữa hai múi, chỉ có một vòng là chưa rõ. Vậy đèn hiện hình của múi này hoặc múi kia, chứ không bao giờ hiện một hình thứ ba.

![Hình 7. Danh sách ba đèn sơn trên bánh xe, đọc từ trong ra ngoài. Cần dò nằm giữa 001 và 011, và chỉ vòng giữa là chưa rõ.](figs/07-vi.svg)

## Mỗi bước hai công tắc

Khi bước xuống khỏi thang, bác Nolbren có đủ hai tay. Nếu mỗi bước gạt đúng hai công tắc thì có đi qua được cả tám hình không? Oliver thử từ $000$ và cứ quay lại mấy hình cũ. Riêng điều ấy chưa chứng tỏ gì, nên họ xem một bước có thể làm số đèn sáng thay đổi ra sao.

| Hai đèn trước khi gạt | Sau khi gạt | Số đèn sáng |
|---|---|---|
| cùng tối | cùng sáng | tăng $2$ |
| một tối, một sáng | một sáng, một tối | giữ nguyên |
| cùng sáng | cùng tối | giảm $2$ |

Không có trường hợp thứ tư, và trong cả ba trường hợp, số chẵn vẫn là số chẵn. Xuất phát từ $000$, tức là có $0$ đèn sáng, ta chỉ gặp được các hình có $0$ hoặc $2$ đèn sáng. Đó là $000$, $011$, $101$ và $110$. Bốn hình còn lại không bao giờ xuất hiện.

![Hình 8. Mỗi bước gạt hai công tắc: bốn hình ở trên tới được từ 000. Bốn hình ở dưới có số đèn sáng lẻ và không bao giờ tới được.](figs/08-vi.svg)

Vậy tấm ván bản lề chỉ hợp với luật mỗi bước một công tắc. Với hai công tắc thì không có danh sách nào như thế cả. Thứ hai tuần sau, cuốn sổ góp ý nằm yên không ai mở. Nghe đâu thuyền trưởng tàu 7 hơi buồn.

## Con đường đã đi

![Hình 9. Từ một ngọn đèn đến danh sách dài bao nhiêu cũng được.](figs/09-vi.svg)

::: {.verse}
**Tấm ván có bản lề**

| Một đèn tối trước, sáng sau,
| Vẽ sơn còn ướt, gập mau ván này.
| Nửa trên đèn mới ngủ say,
| Dưới kia đèn sáng cả ngày lẫn đêm.
| Bản lề, công tắc gạt êm,
| Một lần là đủ, chẳng thêm lần nào.
| Gập hoài, dài đến nhường nao,
| Nghìn dòng vẫn đúng, dò vào làm chi.
:::

Lần này cả xưởng biết rõ bước sau phải làm gì. Thường thì ta biết ít hơn nhiều. Những lúc ấy bác Nolbren có một thói quen giản dị: trong các miếng còn vừa, bác lấy miếng to nhất. Làm thế có chắc sẽ xong không, và xong rồi có tốt không?

## Bí mật toán học

> **Danh sách $L_n$ của $n$ đèn.** $L_1$ là $0,1$. Để có $L_{n+1}$, viết $L_n$ với chữ số $0$ đặt trước mỗi hình, rồi viết $L_n$ theo thứ tự ngược với chữ số $1$ đặt trước mỗi hình.
>
> **Khẳng định.** Với mỗi $n\ge1$, danh sách $L_n$ chứa mỗi hình trong $2^n$ hình gồm $n$ chữ số đúng một lần. Hai hình cạnh nhau trong danh sách khác nhau ở đúng một vị trí. Hình đứng cuối và hình đứng đầu cũng thế.
>
> **Bước cơ sở.** $L_1=0,1$ có các tính chất này.
>
> **Bước quy nạp.** Giả sử $L_n$ có các tính chất ấy. Trong mỗi nửa của $L_{n+1}$, chữ số đầu giữ nguyên, phần còn lại đổi ở một vị trí. Ở chính giữa, và khi quay từ cuối danh sách về đầu, phần còn lại giữ nguyên, chỉ chữ số đầu đổi. Mỗi hình $n$ chữ số xuất hiện một lần với $0$ và một lần với $1$ đứng trước.
>
> **Hai công tắc.** Nếu mỗi bước đổi đúng hai chữ số, số các chữ số $1$ đang chẵn thì vẫn chẵn, đang lẻ thì vẫn lẻ.

Cách đọc các ký hiệu: một hình ở đây là một hàng chữ số $0$ và $1$, cho biết từng đèn tối hay sáng. Chữ $n$ là số đèn. Số $2^n$ là tích của $n$ số $2$, nên $2^3=8$ và $2^{10}=1024$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Mỗi bước một công tắc | Ba con tàu ở cửa bến | Giữa đường không hiện hình sai |
| Việc lớn chứa việc nhỏ | Tấm ván có bản lề | Dựng danh sách cho thêm một đèn |
| Xem các chỗ nối | Hai dòng sát bản lề | Chứng minh danh sách mới đúng |
| Quy nạp | Vẽ, gập, thêm một đèn | Tin chắc vào danh sách không ai đọc hết |
| Mã Gray | Bánh xe có ba vòng | Đánh số các vị trí của bánh xe |
| Chẵn vẫn là chẵn | Bốn hình không bao giờ xuất hiện | Nhận ra khi luật khác không cho danh sách nào |

## Thử nghĩ xem

1. Trong danh sách ba đèn, nếu tàu 0 mang hình $000$ thì tàu nào mang hình $101$?
2. Trong danh sách bốn đèn, đi hết một vòng thì công tắc $d$ của đèn mới nhất được gạt mấy lần, và ở những chỗ nào?
3. Oliver muốn đi qua cả tám hình, bắt đầu từ $000$, kết thúc ở $111$, mỗi bước gạt một công tắc. Cậu không cần quay về. Có làm được không?

::: {.answers}
**Lời giải.** 1. Tàu 6. Danh sách là $000$, $001$, $011$, $010$, $110$, $111$, $101$, $100$, và số tàu bắt đầu từ $0$. 2. Hai lần: một lần ở bản lề, từ dòng 8 sang dòng 9, và một lần từ dòng cuối về dòng đầu. 3. Được. Chính danh sách của cậu trong truyện làm được việc ấy: bảy bước, và hình cuối là $111$.
:::

## Ghi chú lịch sử

**Một bộ mã chưa có tên.** Tháng 11 năm 1947, Phòng thí nghiệm điện thoại Bell nộp đơn xin bằng sáng chế cho một thiết bị biến cường độ tín hiệu thành các xung. Người sáng chế là Frank Gray. Ông muốn một sai lệch nhỏ của chùm tia trong thiết bị không bao giờ biến thành sai lệch lớn của con số, nên hai số liền nhau được gán hai ký hiệu chỉ khác nhau ở một vị trí. Bản mô tả nói rằng có thể tạo bộ mã này từ mã nhị phân thông thường bằng "một kiểu phản xạ", tức là viết ngược lại như soi gương, rằng bộ mã "chưa có tên gọi được công nhận", và gọi đó là mã nhị phân phản xạ.

*Nguồn: F. Gray, "Pulse code communication", [US patent 2,632,058](https://patents.google.com/patent/US2632058A/en), nộp đơn năm 1947, cấp ngày 17 tháng 3 năm 1953.*

**Tám từ trên một vòng tròn.** Viết các chữ số $00010111$ quanh một vòng tròn, rồi lần lượt bắt đầu ở mỗi vị trí trong tám vị trí, đọc ba chữ số liền nhau. Ba chữ số ấy gọi là một từ. Bạn sẽ có đủ tám từ ba chữ số, mỗi từ một lần. Với từ dài bao nhiêu cũng có những vòng như vậy. Nicolaas de Bruijn viết về chúng năm 1946, trong thời gian ông làm việc ở phòng nghiên cứu Philips tại Eindhoven, và ngày nay người ta gọi chúng là dãy de Bruijn. Trong phần xưởng của chương này, bạn có thể xếp một vòng như thế bằng đồng xu.

*Nguồn: MacTutor History of Mathematics Archive, University of St Andrews, [Nicolaas de Bruijn](https://mathshistory.st-andrews.ac.uk/Biographies/De_Bruijn/).*
