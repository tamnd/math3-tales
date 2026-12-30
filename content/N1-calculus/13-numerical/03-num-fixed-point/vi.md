---
title: Lại bỏ vào lần nữa
form: 2
quote: "Tôi đồng ý với cánh cống. Hôm qua tôi cũng đồng ý rồi, có điều hôm qua nó đứng chỗ khác."
by: "Nước trong hồ"
---

NƯỚC SÂU BAO NHIÊU, CỐNG MỞ RỘNG BẤY NHIÊU. Câu ấy in trên tấm biển men treo cạnh bánh lái, chữ xanh nền trắng, nghe đâu do người giữ cống đầu tiên bắt vít vào tường. Làm thế thì cửa mở thành hình vuông, và thùng gỗ lọt qua cửa vuông không bị kẹt. Người ta chỉ biết lý do đến thế.

Nghe thì đơn giản. Cánh cống trượt sang ngang. Buổi sáng, cống đang mở nửa mét, và bác giữ cống xem đồng hồ đo: nước sâu 0,8 mét. Thế là bác mở cống ra 0,8 mét. Nhưng bây giờ nước chảy ra nhiều hơn, và một giờ sau hồ chỉ còn sâu 0,61 mét. Bác khép lại còn 0,61. Một giờ nữa thì nước sâu 0,73.

"Biển bảo sao bác làm vậy," bác giữ cống nói, "mà hễ làm xong là lại thành sai."

Bao nhiêu năm nay ngày nào bác cũng làm thế, và đến trưa thì thôi, đang ở đâu dừng ở đấy. Thứ tư, cô bé Alice hỏi bác rằng hồ có quy tắc nào không. Có. Bố của bác đã đo ở từng độ mở và ghi vào sổ: khi cống đã mở $x$ mét được một giờ thì nước sâu

$$\frac{1}{1+x^2}$$

mét. Ta cứ tin cuốn sổ như thế. Cống đóng thì công thức cho 1 mét, cống mở một mét thì cho nửa mét.

![Hình 1. Cánh cống nhìn từ phía trước, lúc mới mở và một giờ sau. Cửa mở rộng x, và độ sâu của nước đáp lại theo x.](figs/01-vi.svg)

## Con số đứng yên một chỗ

Vậy tấm biển đòi một số $x$ thỏa mãn

$$x=\frac{1}{1+x^2}$$

Số nào được một quy tắc đưa về đúng chính số ấy thì gọi là **điểm bất động** của quy tắc. Ta đã gặp những số như thế trong truyện 6.2, trên sợi dây bị ném trở lại giữa hai cây cọc. Ở đó ta chứng tỏ được rằng điểm bất động có thật. Còn đi tới đó bằng cách nào thì chưa ai bảo.

Ở đây điểm ấy cũng có thật, và một hình vẽ cho thấy điều đó. Hãy vẽ độ sâu theo độ mở, rồi vẽ đường chéo, nơi hai con số bằng nhau. Đường cong bắt đầu ở trên đường chéo, tại độ cao 1, kết thúc ở dưới đường chéo, và không nhảy bậc. Chỗ hai đường cắt nhau là chỗ tấm biển được hài lòng.

![Hình 2. Độ mở ở chiều ngang, độ sâu ở chiều đứng. Trên đường chéo, hai số bằng nhau. Đường cong gặp đường chéo một lần, gần 0,68.](figs/02-vi.svg)

Vậy đi tới đó bằng cách nào? Bác giữ cống có sẵn một cách, chỉ không biết đó là một phương pháp. Bác bỏ một số vào quy tắc, lấy số vừa ra, rồi lại bỏ vào. Làm như vậy gọi là **phép lặp**. Làm trên mặt nước thì mỗi bước mất của bác một giờ. Làm trên máy thì mất một phút, và chẳng ai phải quay bánh lái.

Alice bắt đầu từ 0,5 như bác giữ cống. Oliver không tin vào một chỗ xuất phát duy nhất, nên cậu bắt đầu từ 0,9, và hai bạn ghi hai dãy số cạnh nhau.

| Lượt | Alice | Oliver | Cách nhau |
|---:|---:|---:|---:|
| 0 | 0,5 | 0,9 | 0,4 |
| 1 | 0,8 | 0,5525 | 0,2475 |
| 2 | 0,6098 | 0,7663 | 0,1565 |
| 3 | 0,7289 | 0,6301 | 0,0988 |
| 4 | 0,6532 | 0,7158 | 0,0626 |
| 5 | 0,7008 | 0,6614 | 0,0394 |
| 6 | 0,6707 | 0,6959 | 0,0252 |

Cả hai dãy đều nhảy qua nhảy lại, cao quá, thấp quá, rồi lại cao quá. Nhưng những cú nhảy ngắn dần, và hai dãy xích lại gần nhau. Sau mười hai lượt, Alice đến 0,68 và số ấy chỉ còn xê dịch chút ít. Trên hình, bạn có thể đi theo cô: đi thẳng đứng đến đường cong, đi ngang đến đường chéo, rồi lại đi thẳng đứng đến đường cong. Cô đi quanh giao điểm theo một đường xoắn ốc vuông góc.

![Hình 3. Đường đi của bác giữ cống từ 0,5. Đi thẳng đứng đến đường cong nghĩa là dùng quy tắc. Đi ngang đến đường chéo nghĩa là lấy kết quả bỏ vào lại.](figs/03-vi.svg)

::: {.verse}
**Cống và hồ**

| Bác hỏi hồ sâu mấy,
| Rồi mở cống theo hồ.
| Cống mở, hồ lại cạn,
| Số cũ thành quá to.
|
| Bác khép vào một ít,
| Hồ lại đầy thêm dần.
| Hai bên cùng đỡ chạy,
| Rồi gặp nhau thật gần.
:::

## Cánh cống đập rầm rầm

Chia trên máy thì mệt, và Oliver nghĩ ra cách để khỏi phải chia. Nhân hai vế của phương trình với $1+x^2$, ta được $x+x^3=1$, vậy

$$x=1-x^3$$

Vẫn phương trình ấy, vẫn nghiệm ấy, chỉ khác bề ngoài, mà giờ chẳng cần phép chia nào. Cậu chắc chắn đến mức nhờ bác giữ cống quay luôn cánh cống thật, để mọi người cùng xem nó dừng lại. Bác nắm lấy bánh lái. Oliver bắt đầu từ 0,5 và đọc to từng kết quả.

| Lượt | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Quy tắc của Oliver | 0,5 | 0,875 | 0,330 | 0,964 | 0,104 | 0,999 | 0,003 | 1,000 | 0,000 |

Đến 0,964 bác kéo cống gần như mở toang. Đến 0,104 bác đẩy cống gần như đóng kín. Rồi mở, đóng, mở, đóng, lần nào cũng rầm một tiếng, và đàn vịt cất cánh khỏi mặt hồ, bỏ đi nơi khác. "Quy tắc này thì bác theo được," bác giữ cống vừa nói vừa thở. "Đều đặn ra phết."

Cứ thế mà quay thì sẽ còn mãi như vậy. Máy lần lượt hiện 1,000 rồi 0,000, còn con số nằm giữa, chính là nghiệm của phương trình, thì không bao giờ tới.

![Hình 4. Cũng xuất phát từ 0,5 nhưng theo quy tắc của Oliver. Đường xoắn ốc đi ra ngoài, tới các góc của hình vuông.](figs/04-vi.svg)

## Bên kéo lại, bên đẩy ra

Hai quy tắc có cùng một điểm bất động. Vậy khác nhau ở chỗ nào?

Hãy xem mỗi quy tắc làm gì với hai số ở gần nhau. Quy tắc của Alice đưa 0,5 và 0,9 tới 0,8 và 0,5525. Trước đó hai số cách nhau 0,4, sau đó còn cách nhau 0,2475. Trong bảng thứ nhất, khoảng cách ở dòng nào cũng nhiều nhất bằng 0,65 khoảng cách ở dòng ngay trên. Nếu mọi cặp số đều như thế thì ta có thể cho một trong hai dãy xuất phát từ chính điểm bất động. Dãy ấy đứng yên một chỗ. Dãy kia đành phải tiến lại gần, sau mỗi lượt chỉ còn cách nhiều nhất 0,65 khoảng cách cũ.

Quy tắc như thế gọi là **ánh xạ co**: nó kéo mọi cặp số lại gần nhau, theo cùng một hệ số nhỏ hơn 1.

Quy tắc của Oliver đưa 0,6 và 0,8 tới 0,784 và 0,488. Trước đó hai số cách nhau 0,2, bây giờ cách nhau 0,296. Ở gần điểm bất động, quy tắc này đẩy các số ra xa nhau, và vì thế cũng đẩy chúng ra xa điểm bất động.

Có phải thử mọi cặp không? Không, vì đã có đạo hàm. Khi đưa một mẩu ngắn qua quy tắc, độ dốc cho biết mẩu ấy dài ra gấp mấy lần. Tại điểm bất động, đường cong của bác giữ cống có độ dốc khoảng $-0{,}63$, còn đường của Oliver khoảng $-1{,}40$. Dấu trừ làm cho các dãy nhảy từ bên này sang bên kia. Độ lớn mới quyết định: nhỏ hơn 1 thì sai số co lại, lớn hơn 1 thì sai số phình ra. Mà đường cong của bác giữ cống không chỗ nào dốc quá 0,65. Theo định lý giá trị trung bình ở Chương 8, điều này đúng cho mọi cặp số, vì độ chênh giữa hai giá trị bằng độ dốc tại một chỗ nào đó ở giữa, nhân với khoảng cách của hai số.

![Hình 5. Một mẩu ngắn đi qua từng quy tắc. Quy tắc của bác giữ cống làm mẩu ấy ngắn đi, quy tắc của Oliver làm mẩu ấy dài ra. Các mũi tên bắt chéo vì cả hai độ dốc đều nhỏ hơn 0.](figs/05-vi.svg)

Thế nên trước khi bỏ số vào, phải để ý phương trình được viết thế nào. Cùng một nghiệm, viết dạng này thì bị kéo lại, viết dạng kia thì bị đẩy ra. Và còn cần một điều nữa: các kết quả phải ở lại nơi quy tắc còn co, không thì lượt sau có thể gặp độ dốc khác. Ở đây thì không lo, vì quy tắc của bác giữ cống ở đâu cũng có độ dốc nhiều nhất 0,65.

## Bao giờ thì bỏ tay khỏi bánh lái?

Mười một giờ, bác giữ cống hỏi còn thiếu bao nhiêu nữa. Alice không biết con số thật. Nhưng cô biết bước nhảy cuối của mình.

Nếu bước cuối dài 1 xentimét thì bước tiếp theo dài nhiều nhất 0,65 xentimét, bước sau nữa nhiều nhất $0{,}65^2$, và cứ thế mãi. Tất cả các bước ấy cộng lại, tính bằng xentimét, nhiều nhất là

$$0{,}65+0{,}65^2+0{,}65^3+\cdots=\frac{0{,}65}{1-0{,}65}$$

theo chuỗi hình học ở Chương 4, và số này nhỏ hơn 1,9. Vậy dù còn gì ở phía trước, phần ấy vẫn chưa tới 1,9 lần bước cuối. Muốn nói thế chỉ cần biết hệ số, còn đáp số thì không cần biết.

Bước thứ mười hai của Alice đi từ 0,6835 đến 0,6817, dài khoảng hai milimét. Vậy cô còn cách con số của tấm biển chưa tới bốn milimét. Với một cánh cống nặng bằng con bò thì thế là đủ.

## Con đường đã đi

![Hình 6. Một phương trình, hai cách viết, hai kết cục. Độ dốc tại điểm bất động quyết định.](figs/06-vi.svg)

Trưa, chuông rung, và cống đứng ở 0,68. Bác giữ cống ra xem đồng hồ đo. Nước sâu 0,68 mét. Bác quay lại bên bánh lái, nhìn tấm biển, và suốt một giờ không phải làm gì, đến nỗi bác phải tập cho quen.

Mười hai giờ kém hai mươi hôm thứ năm, lúc đàn vịt vừa quay về, có một lá thư đến. Sở Thủy lợi muốn biết quả bóng chìm sâu bao nhiêu, chính xác đến mười chữ số, và phải có trước mười hai giờ trưa. Chia đôi thì cần chừng ba mươi bước, mà xích lại gần theo một hệ số cố định cũng chẳng nhanh hơn. Có cách nào càng đi càng nhanh không?

## Bí mật toán học

> **Điểm bất động.** Số $p$ là điểm bất động của $g$ nếu $g(p)=p$. Phép lặp là $x_{n+1}=g(x_n)$, xuất phát từ $x_0$.
>
> **Ánh xạ co.** Giả sử $g$ đưa đoạn $[a,b]$ vào chính đoạn ấy, và có một số $L<1$ sao cho $\lvert g(x)-g(y)\rvert\le L\,\lvert x-y\rvert$ với mọi $x$ và $y$ trong đoạn. Khi đó $g$ có đúng một điểm bất động $p$ trong đoạn, và phép lặp tiến đến $p$ dù xuất phát từ đâu trong $[a,b]$.
>
> **Gần đến đâu.** $\lvert x_n-p\rvert\le L^n\lvert x_0-p\rvert$, và $\lvert x_n-p\rvert\le\dfrac{L}{1-L}\,\lvert x_n-x_{n-1}\rvert$.
>
> **Phép thử.** Nếu $g$ khả vi và $\lvert g'(x)\rvert\le L<1$ trên $[a,b]$ thì điều kiện thứ hai được thỏa mãn. Nếu $\lvert g'(p)\rvert>1$ thì hễ dãy đến gần $p$ mà không trúng $p$ là bị đẩy ra.

Cách đọc các ký hiệu: $x_n$ là số có được sau $n$ lượt. $\lvert x-y\rvert$ là khoảng cách giữa $x$ và $y$. Chữ $L$ là hệ số co. Phép thử dựa vào định lý giá trị trung bình: $g(x)-g(y)=g'(c)(x-y)$ với một số $c$ nào đó nằm giữa $x$ và $y$.

Vì sao có điểm bất động? Ánh xạ co thì không nhảy bậc, lại đưa đoạn vào chính đoạn ấy, nên truyện 6.2 cho ta một điểm. Vì sao chỉ có một? Nếu có hai điểm $p$ và $q$ thì khoảng cách giữa chúng nhiều nhất bằng $L$ lần chính nó, mà điều ấy chỉ xảy ra khi khoảng cách bằng 0.

Với bác giữ cống, $g(x)=\dfrac1{1+x^2}$ và $g'(x)=\dfrac{-2x}{(1+x^2)^2}$. Chỗ dốc nhất là $x=\dfrac1{\sqrt3}$, độ lớn của độ dốc ở đó là $\dfrac{3\sqrt3}8\approx0{,}6495$, nên lấy $L=0{,}65$ là được. Quy tắc đưa $[0,1]$ vào $[\frac12,1]$.

Phải có một hệ số chung cho mọi cặp. Quy tắc $x+\dfrac1x$ trên mọi số từ 1 trở lên cũng kéo từng cặp lại gần nhau, nhưng không có hệ số chung nào nhỏ hơn 1. Quy tắc ấy không có điểm bất động nào, vì $\dfrac1x$ khác 0, và dãy của nó cứ đi lên mãi không dừng. Định lý trong khung là trường hợp đầu tiên của một định lý tổng quát hơn nhiều, mang tên Stefan Banach.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Điểm bất động | Độ mở bằng độ sâu | Giải $x=g(x)$ |
| Phép lặp | Lại bỏ vào lần nữa | Tới nơi mà không cần công thức |
| Ánh xạ co | Hai dãy xích lại gần nhau | Biết chắc dãy sẽ dừng lại |
| Hai cách viết | Một cánh cống đứng yên, một cánh cống đập rầm rầm | Bị đẩy ra thì đổi cách viết |
| Độ dốc tại điểm bất động | Một mẩu ngắn đi hoặc dài ra | Nhìn ngay ra nhỏ hơn 1 hay lớn hơn 1 |
| Bước cuối | Còn thiếu chưa tới 1,9 lần bước cuối | Biết lúc dừng mà không cần đáp số |

## Thử nghĩ xem

1. Cho quy tắc $g(x)=\frac12x+3$. Điểm bất động là số nào? Xuất phát từ 0 và làm ba lượt. Khoảng cách thay đổi thế nào?
2. Quy tắc $g(x)=\dfrac2x$ có điểm bất động $\sqrt2$. Xuất phát từ 1 thì sao? Độ dốc tại $\sqrt2$ là bao nhiêu?
3. Trong truyện 6.2 có người bấm nút cos hết lần này đến lần khác và tới khoảng 0,739. Ở đó cosin có độ dốc khoảng $-0{,}67$. Điều này có giải thích được không?

::: {.answers}
**Lời giải.** 1. Từ $x=\frac12x+3$ ta được $x=6$. Ba lượt cho 3, rồi 4,5, rồi 5,25. Khoảng cách đến 6 lần lượt là 6; 3; 1,5; 0,75, mỗi số bằng nửa số trước. 2. Dãy là 1, 2, 1, 2 và cứ thế, không dừng lại mà cũng không văng ra. Đạo hàm là $-\dfrac2{x^2}$, tại $\sqrt2$ bằng $-1$. Độ lớn 1 nằm đúng ranh giới, nơi phép thử không nói gì. 3. Có, khi đã ở gần: độ lớn 0,67 nhỏ hơn 1, nên mỗi lần bấm sai số chỉ còn chừng hai phần ba. Dù xuất phát từ đâu, sau hai lần bấm đầu ta cũng ở giữa 0,54 và 1, mà ở đó độ dốc của cosin có độ lớn nhiều nhất 0,85, nên cả dãy dừng lại.
:::

## Ghi chú lịch sử

**Một độ ở Samarkand.** Nhà toán học al-Kashi làm những công trình hay nhất của mình ở Samarkand, nơi ông đến với hoàng thân Ulugh Beg. Tháng 7 năm 1424, ông viết xong một cuốn sách, trong đó số $2\pi$ được tính đến mười sáu chữ số thập phân. Trong tác phẩm cuối cùng, viết về dây cung và sin, ông tính sin của một độ cũng chính xác như thế. Đường đi qua một phương trình bậc ba, gắn với bài toán cổ là chia một góc thành ba phần bằng nhau. Ông giải phương trình ấy từng bước bằng một phương pháp lặp. Ở châu Âu, suốt một thời gian dài không ai biết những phát hiện của ông, mãi đến thế kỷ mười chín và hai mươi các nhà sử học mới nghiên cứu.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Ghiyath al-Din Jamshid Mas'ud al-Kashi", MacTutor History of Mathematics Archive, Đại học St Andrews.*
