---
title: Ngọn đèn không già đi
form: 2
quote: "Người ta bảo tôi đến hạn rồi. Tôi hỏi hạn gì, chẳng ai trả lời được."
by: "Ngọn đèn trên cửa quán, hôm tròn một tuổi"
---

Hôm ngọn đèn trên cửa quán trà tròn một tuổi, Oliver mang đến cho đèn một chiếc bánh kem và một người kế nhiệm. Người kế nhiệm là chiếc đèn mới, còn nằm trong hộp. Cậu đọc thấy loại đèn này trung bình cháy được mười tháng, thế mà ngọn đèn kia đã cháy mười hai tháng. Cậu bảo như vậy là quá hạn hai tháng rồi, khôn ngoan thì thay luôn đi, kẻo có hôm đèn tắt, bỏ khách đứng giữa sương mù.

Bà chủ quán cắt bánh, còn cái hộp thì để nguyên không mở. Bà bảo đèn này không mòn đi được. Tối nào bà cũng châm dầu, bấc cụt thì bà thay bấc mới. Chỉ tai nạn mới làm đèn hỏng: một cơn gió mạnh, một con bướm đêm quá vội, một ông khách vung ô. Khi ấy bóng vỡ, thế là hết một đời đèn. Người thợ đã bán hàng nghìn chiếc như vậy, và mười tháng là trung bình của tất cả.

Một ngọn đèn đã cháy một năm có gần ngày tắt hơn chiếc đèn mới trong hộp không?

![Hình 1. Ngọn đèn trên cửa với chiếc bánh sinh nhật, và chiếc đèn mới trong hộp. Đèn nào sẽ cháy lâu hơn?](figs/01-vi.svg)

## Một nghìn ngọn đèn

Trước hết phải nói rõ tai nạn là thế nào. Cơn gió không hỏi đèn bao nhiêu tuổi. Vậy ta giả định rằng ở tuổi nào mối nguy cũng như nhau: mỗi tháng, trong số những đèn còn cháy, mất đi chừng một phần mười.

Lấy 1000 ngọn đèn, mỗi tháng đến xem một lần. Đèn nào còn cháy thì tắt với xác suất $\frac1{10}$, bất kể trước đó ra sao. Đây chính là kiểu đợi ở Chương 5, khi mỗi ngày rút thăm một lần để đợi vương miện. Sau một tháng còn chừng 900 đèn, sau hai tháng 810, sau ba tháng 729.

Nhưng gió đâu có đợi đến cuối tháng mới thổi. Vậy hãy đến xem mỗi tháng hai lần, mỗi lần với xác suất $\frac1{20}$. Hoặc ngày nào cũng xem, một tháng 30 lần, mỗi lần $\frac1{300}$.

| Bao lâu xem một lần | Xác suất mỗi lần | Còn cháy sau 12 tháng, trong 1000 đèn |
|---|---:|---:|
| mỗi tháng một lần | 1/10 | $1000\cdot0{,}9^{12}\approx282$ |
| mỗi tháng hai lần | 1/20 | $1000\cdot0{,}95^{24}\approx292$ |
| mỗi ngày một lần | 1/300 | $1000\cdot(\tfrac{299}{300})^{360}\approx301$ |

Xem càng dày, con số càng tiến gần đến một giá trị. Đó chính là giới hạn đã sinh ra số $e\approx2{,}718$: khi $n$ tăng, $\bigl(1-\frac xn\bigr)^n$ tiến đến $e^{-x}$. Ở đây $x$ bằng $12\cdot\frac1{10}=1{,}2$, và máy tính cho $e^{-1{,}2}\approx0{,}301$, tức 301 trong 1000 đèn. Cũng như thế, xác suất để một ngọn đèn vẫn còn cháy sau $t$ tháng là

$$\mathbb P(T>t)=e^{-t/10}.$$

Thời gian chờ $T$ tuân theo quy tắc này thì có **phân phối mũ**, viết là $T\sim\mathrm{Exp}(\lambda)$. Số $\lambda$, đọc là "lam-đa", là **tốc độ**, tức số tai nạn trung bình trong một tháng. Để đếm, hãy tưởng tượng một cái móc treo đèn, đèn nào hỏng là có đèn khác thay ngay. Ở đây cứ mười tháng có một tai nạn, vậy $\lambda=\frac1{10}$. Nói chung xác suất phải đợi lâu hơn $t$ là $e^{-\lambda t}$.

![Hình 2. Một nghìn ngọn đèn. Đèn tắt với tốc độ một phần mười số còn cháy mỗi tháng. Càng ít đèn còn cháy thì càng ít đèn tắt, nên đường cong xuống mỗi lúc một chậm.](figs/02-vi.svg)

Quanh thời điểm $t$, xác suất dày bao nhiêu? Ở thời điểm nào đèn cũng tắt với tốc độ một phần mười số còn cháy mỗi tháng. Vậy mật độ là $\lambda e^{-\lambda t}$, tức tốc độ nhân với phần còn lại. Mật độ cao nhất ở lúc đầu, không phải vì đèn mới thì yếu, mà vì lúc đầu có nhiều đèn nhất.

Tốc độ không phải là xác suất tắt trong trọn một tháng. Trong tháng đầu, 1000 đèn tắt mất 95 chứ không phải 100, vì đèn đã tắt thì không tắt thêm lần nữa.

## Trung bình mười tháng

Vì sao tốc độ $\frac1{10}$ lại cho trung bình bằng 10? Cứ để cả 1000 ngọn đèn cháy đến cùng, mỗi đèn cháy được bao nhiêu tháng thì ghi bấy nhiêu, rồi cộng hết lại. Mỗi tháng cháy như thế ứng với $\frac1{10}$ tai nạn, mà rốt cuộc có đúng 1000 tai nạn, mỗi đèn một lần. Vậy có tất cả 10 000 tháng sáng, chia ra mỗi đèn 10 tháng. Nói chung kỳ vọng là $\frac1\lambda$. Độ lệch chuẩn cũng bằng $\frac1\lambda$. Muốn thấy điều này phải tính một tích phân, ở đây ta tạm tin.

| Số tháng | 0 | 3 | 10 | 12 | 20 | 30 |
|---|---:|---:|---:|---:|---:|---:|
| Số đèn còn cháy | 1000 | 741 | 368 | 301 | 135 | 50 |

Hãy nhìn cột 10 tháng. Đến đúng mức trung bình thì chỉ còn 368 đèn cháy. Một nửa đã tắt ngay từ 6,9 tháng, vào khoảng $0{,}69$ của kỳ vọng, vì $e^{-0{,}69}\approx\frac12$. Thời gian ấy là trung vị, mà bên vật lý gọi là chu kỳ bán rã. Mấy ngọn đèn cháy đến ba năm đã kéo trung bình lên.

::: {.verse}
**Sinh nhật ngọn đèn**

| Mang đèn một chiếc bánh kem,
| Mừng đèn một tuổi, hỏi thêm một điều:
| "Cháy lâu có thấy xế chiều?"
| Đèn rằng: "Gió chẳng hỏi nhiều, gió qua.
| Còn mười tháng nữa với ta,
| Tính trung bình vậy, hôm qua cũng mười.
| Ngọn đèn mới thắp tươi cười,
| Cũng chừng ấy tháng, cũng mười, chẳng hơn."
:::

## Quá khứ đáng giá bao nhiêu

Giờ đến chuyện sinh nhật. Trong 1000 đèn, có 301 đèn cháy được một năm trở lên. Bao nhiêu đèn trong số đó cháy thêm sáu tháng nữa? Sau 18 tháng còn $1000\,e^{-1{,}8}\approx165$ đèn, mà 165 trên 301 là chừng $0{,}55$. Còn trong 1000 đèn *mới*, bao nhiêu đèn cháy được sáu tháng? Là $1000\,e^{-0{,}6}\approx549$, lại $0{,}55$.

Đèn bao nhiêu tuổi, đợi thêm bao lâu, hai số ấy vẫn khớp nhau. Nếu đèn đã cháy $s$ tháng thì xác suất cháy thêm $t$ tháng nữa là

$$\frac{\mathbb P(T>s+t)}{\mathbb P(T>s)}=\frac{e^{-\lambda(s+t)}}{e^{-\lambda s}}=e^{-\lambda t}=\mathbb P(T>t).$$

Tuổi $s$ đã triệt tiêu. Người ta nói phân phối mũ có tính **không nhớ**. Trên hình, ta cắt bỏ năm đầu, kéo phần còn lại cao lên cho bắt đầu lại từ 1000, và gặp lại đúng đường cong cũ.

![Hình 3. Cắt bỏ năm đầu. Phần còn lại, kéo cao lên, lại là nguyên đường cong ban đầu.](figs/03-vi.svg)

Vậy ngọn đèn trên cửa có tương lai giống hệt chiếc đèn trong hộp, và trung bình còn cháy mười tháng nữa. Ai thay sớm thì tốn một chiếc đèn mà chẳng được gì.

Oliver hỏi thế hai tháng kia biến đi đâu. Trung bình là mười, đèn đã được mười hai, sao còn trông mong mười nữa? Con số mười là trung bình của cả 1000 đèn, mà 699 đèn đã không sống đến sinh nhật này. Còn 301 đèn đến được thì cháy trung bình 22 tháng, gồm mười hai tháng đã qua và mười tháng sắp tới.

Ấm nước ở câu chuyện trước thì khác. Ấm có tiếng cồng chín giờ, mỗi phút im lặng lại đưa tiếng cồng đến gần thêm một phút.

## Còn ai hay quên nữa?

Biết đâu các phân phối khác cũng quên được? Gọi $G(t)$ là phần đèn mới cháy lâu hơn $t$ tháng. Quên nghĩa là: trong số đèn đã cháy $s$ tháng, phần cháy thêm $t$ tháng nữa cũng vẫn là $G(t)$. Vậy

$$G(s+t)=G(s)\,G(t).$$

Giả sử sau một tháng còn $0{,}81$ số đèn. Sau nửa tháng còn bao nhiêu? Hai nửa tháng làm thành một tháng, nên phần ấy nhân với chính mình phải bằng $0{,}81$. Vậy là $0{,}9$, tức căn bậc hai. Bây giờ gọi $q$ là phần còn cháy sau một tháng, bằng bao nhiêu cũng được. Sau hai tháng là $q\cdot q=q^2$, sau $n$ tháng là $q^n$, sau nửa tháng là $\sqrt q$. Cũng thế, một phần ba tháng cho căn bậc ba, và phân số $\frac mn$ nào cũng cho $q^{m/n}$. Những thời điểm không phải phân số thì nằm kẹp giữa các phân số, muốn sát bao nhiêu cũng được. Mà phần đèn còn cháy không bao giờ tăng theo thời gian, nên chẳng còn chỗ để lệch đi: $G(t)=q^t$ với mọi $t$.

Vậy một con số duy nhất, phần còn lại sau một tháng, quyết định cả đường cong. Số ấy không thể là 1, vì khi đó đèn không bao giờ tắt. Cũng không thể là 0, vì các căn của 0 cũng là 0: khi đó sau nửa tháng, sau một phần ba tháng, sau quãng ngắn đến mấy cũng chẳng còn gì, và không đèn nào cháy được lúc nào. Với mỗi số nằm giữa có một tốc độ sao cho $q=e^{-\lambda}$, và $q^t=e^{-\lambda t}$. Thời gian chờ nào quên được, và quên ở mọi tuổi, thì có phân phối mũ. Không có phân phối nào khác.

Thứ gì mòn đi thì không quên. Ở cửa sổ bà chủ quán có một cây nến, cháy hết vào một lúc nào đó từ 8 đến 12 giờ sau khi thắp, lúc nào cũng như lúc nào. Hãy so hai bên.

| Đã cháy được | Nến: xác suất cháy thêm 2 giờ | Đèn: xác suất cháy thêm 2 tháng |
|---:|---:|---:|
| 0 | 1 | 0,82 |
| 6 | 1 | 0,82 |
| 8 | 1/2 | 0,82 |
| 9 | 1/3 | 0,82 |

Cây nến đã cháy tám giờ không còn bằng cây nến mới. Trước một buổi tối dài, thay nến là phải, và quy tắc của Oliver là quy tắc dành cho nến.

![Hình 4. Xác suất nến cháy thêm hai giờ và đèn cháy thêm hai tháng, theo từng tuổi. Nến già đi, đèn thì không.](figs/04-vi.svg)

## Hai ngọn đèn

Ở cầu thang còn một ngọn đèn nữa, treo chỗ gió lùa, trung bình cháy được 5 tháng. Bao lâu nữa thì một trong hai ngọn tắt, bất kể ngọn nào? Oliver đoán chừng 5 tháng, vì thường thì đèn cầu thang tắt trước.

Có hai mối nguy cùng rình, và chúng không biết gì về nhau: chẳng cơn gió nào thổi tới được cả hai nơi. Đó là điều ta giả định, và nhờ thế mới được nhân hai xác suất. Xác suất để sau $t$ tháng cả hai đèn vẫn cháy là

$$e^{-t/10}\cdot e^{-t/5}=e^{-\left(\frac1{10}+\frac15\right)t}=e^{-\frac3{10}t}.$$

Vậy nếu hai thời gian chờ độc lập và cùng có phân phối mũ, thì thời gian chờ đến cái xảy ra trước cũng có phân phối mũ, và hai tốc độ cộng lại với nhau. Kỳ vọng là $\frac{10}3$, chừng 3,3 tháng, ngắn hơn cả 5 tháng. Trung bình trong mười tháng có một tai nạn ở cửa và hai ở cầu thang, nên khoảng một phần ba số lần đèn trên cửa tắt trước.

![Hình 5. Đèn này, đèn kia, và cả hai cùng cháy. Sau 3 tháng xác suất để cả hai còn cháy là 0,741 · 0,549, chừng 0,407.](figs/05-vi.svg)

Phân phối này dùng cho những thứ hỏng vì rủi ro chứ không phải vì tuổi. Nguyên tử carbon 14 không mòn đi. Cứ 5700 năm thì chừng một nửa số nguyên tử còn lại phân rã, và một nguyên tử đã đợi cả triệu năm vẫn y như mới. Từ phần còn lại trong một mẩu gỗ cổ, người ta tính ra cái cây thôi lớn từ bao giờ. Với con người, đôi giày hay cây nến thì phân phối này sai, vì những thứ ấy có già đi.

## Con đường đã đi

![Hình 6. Từ chiếc bánh sinh nhật đến phân phối duy nhất biết quên.](figs/06-vi.svg)

::: {.verse}
**Nến và đèn**

| Nến cháy thì ngắn lại,
| Nhìn là biết bao lâu.
| Đèn cháy thì vẫn thế,
| Đêm này như đêm đầu.
|
| Cắt bỏ năm đã qua,
| Kéo phần sau lên cao
| Cho vừa bằng số một:
| Vẫn đường cong hôm nào.
|
| Thứ gì không biết tuổi
| Chỉ có một cách rơi:
| Mỗi tháng vơi một phần
| Như nhau, đến cuối đời.
:::

Chiếc đèn mới được cất vào tủ, nơi không có gió và chẳng ông khách nào vung ô. Rồi mọi người ăn bánh dưới ngọn đèn cũ.

Bà chủ quán rót ba tách trà để uống với bánh, rót bằng mắt như mọi khi. Có tách đầy hơn một chút, có tách vơi hơn một chút. Ấm nước thì reo lúc nào cũng được, ngọn đèn thì quên. Còn một bàn tay lần nào cũng muốn làm y như nhau thì theo phân phối nào?

## Bí mật toán học

> **Phân phối mũ:** $T\sim\mathrm{Exp}(\lambda)$ với tốc độ $\lambda>0$ có mật độ $\lambda e^{-\lambda t}$ khi $t\ge0$ và $0$ khi $t<0$. Do đó $\mathbb P(T>t)=e^{-\lambda t}$ với $t\ge0$.
>
> **Kỳ vọng, phương sai, trung vị:** $\mathbb E[T]=\frac1\lambda$, $\operatorname{Var}(T)=\frac1{\lambda^2}$, và một nửa xác suất nằm trước $\frac{\ln2}\lambda\approx\frac{0{,}69}\lambda$.
>
> **Không nhớ:** $\mathbb P(T>s+t\mid T>s)=\mathbb P(T>t)$ với mọi $s,t\ge0$. Thời gian ngẫu nhiên dương nào có tính chất này thì có phân phối mũ.
>
> **Cái đến trước trong hai:** nếu $S\sim\mathrm{Exp}(\lambda)$ và $T\sim\mathrm{Exp}(\mu)$ độc lập thì $\min(S;\ T)\sim\mathrm{Exp}(\lambda+\mu)$.

Ở dòng thứ ba, $\ln2\approx0{,}693$ là số thỏa mãn $e^{\ln2}=2$. Hãy cẩn thận với con số trong ngoặc của $\mathrm{Exp}$. Ở đây số ấy là tốc độ. Có sách và có chương trình lại viết kỳ vọng vào chỗ ấy, và khi đó $\mathrm{Exp}(10)$ là ngọn đèn của chúng ta chứ không phải ngọn đèn mỗi tháng tắt mười lần. Kỳ vọng và trung vị có thể đối chiếu với bảng ở trên, còn phương sai tính từ tích phân của $t^2\lambda e^{-\lambda t}$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phân phối mũ | Một nghìn ngọn đèn, tuổi nào mối nguy cũng như nhau | Mô tả thời gian chờ một tai nạn |
| Tốc độ và kỳ vọng | 10 000 tháng sáng, 1000 tai nạn | Đổi từ số này sang số kia: $\frac1\lambda$ |
| Trung vị | Sau 6,9 tháng đã tắt một nửa | Thấy rằng trung bình không phải là điều thường gặp |
| Không nhớ | Đường cong bị cắt mất năm đầu | Quyết định xem thay sớm có ích không |
| Chỉ một phân phối biết quên | Nửa tháng thì lấy căn bậc hai | Nhận ra phân phối từ một tính chất |
| Cái đến trước trong hai | Đèn trên cửa và đèn chỗ gió lùa | Cộng hai tốc độ |

## Thử nghĩ xem

1. Một ngọn đèn đã cháy hai năm. Xác suất để đèn cháy thêm một năm nữa là bao nhiêu?
2. Lần nào bà chủ quán cũng thay nến ở cửa sổ sau 8 giờ. Bà được gì và mất gì?
3. Đèn trên cửa và đèn cầu thang đang cùng cháy. Có thể nào đèn trên cửa lại tắt trước không, và như thế có bất công không?

::: {.answers}
**Lời giải.** 1. Là $e^{-1{,}2}\approx0{,}30$, y như đèn mới. Hai năm kia không được tính. 2. Cửa sổ không lúc nào tối, vì nến nào cũng cháy ít nhất 8 giờ. Đổi lại, mỗi cây nến bà bỏ phí trung bình 2 giờ, vì nến cháy trung bình 10 giờ. 3. Có thể, khoảng một phần ba số lần, như đã thấy ở trên. Chẳng có gì bất công. Tốc độ nhỏ thì tai nạn hiếm hơn, nhưng vẫn có thể xảy ra.
:::

## Ghi chú lịch sử

**Bóng đèn sống qua trăm tuổi.** Trong trạm cứu hỏa ở Livermore, bang California, có một bóng đèn được lắp lần đầu năm 1901. Bóng đèn chuyển chỗ năm 1903 và năm 1976. Tháng 5 năm 2013 nguồn điện hỏng, đèn tối mất ít nhất chín tiếng rưỡi. Có người cắm điện lại, và đèn lại sáng. Bây giờ đèn chỉ dùng 4 watt, hồi mới thì dùng 60 watt. Một bóng đèn không chứng minh được gì về phân phối của các bóng đèn, và bóng này được chọn ra chính vì nó già.

*Nguồn: trang "Facts" của ủy ban chăm sóc bóng đèn, centennialbulb.org.*

**Những nguyên tử tự vỡ.** Trong bài giảng nhận giải Nobel năm 1908, Ernest Rutherford kể về radium như sau: "Mỗi giây có một phần rất nhỏ các nguyên tử radium được coi là trở nên không bền và vỡ ra dữ dội." Giây nào cũng cùng một phần như thế, và đó chính là phân phối của ngọn đèn.

*Nguồn: E. Rutherford, "The Chemical Nature of the Alpha Particles from Radioactive Substances", bài giảng Nobel, 11 tháng 12 năm 1908.*
