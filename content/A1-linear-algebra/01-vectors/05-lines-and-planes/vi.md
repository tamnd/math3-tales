---
title: Những con đường gặp nhau trên trời
form: 2
quote: "Trên bản đồ, đường bay của hai chúng tôi cắt nhau thật. May mà chẳng ai bay trên bản đồ."
by: "Phi công của chiếc máy bay phía trên"
---

Oliver đội một cái nồi trên đầu, vì hai chiếc máy bay sắp rơi xuống làng. Cậu đã thấy hai vệt trắng lao về phía nhau ngay trên ống khói. Thế là cậu vớ thêm cái ô, chạy một mạch lên đài thiên văn trên đồi phía bắc. Cô bé Alice ôm sổ chạy theo sau, còn giáo sư Abel cứ thong thả đi bộ: hai vệt trắng ấy ông cũng nhìn rồi.

Lên đến đỉnh đồi, Oliver trèo lên một gốc cây cụt, vung ô lên trời. "Họ sắp đâm vào nhau rồi!" cậu hét. Hai vệt trắng cắt qua nhau. Chẳng có gì rơi xuống, trừ một giọt nước mưa nằm trong nếp ô từ hồi tháng Tư.

![Hình 1. Oliver trên gốc cây cụt và hai vệt máy bay.](figs/01-vi.svg)

::: {.verse}
**Oliver cảnh báo bầu trời**

| Cậu vung ô, giậm gót,
| Hét: "Quay lại ngay thôi!"
| Con cừu đang gặm cỏ
| Lặng lẽ bỏ xuống đồi.
|
| Anh trước chín cây số,
| Anh sau cao đúng mười,
| Lại muộn hơn một phút:
| Về ăn tối cả rồi.
|
| Thấy hai đường bắt chéo
| Trên nền trời xanh lơ,
| Hãy hỏi đường cao thấp,
| Rồi hỏi phút, hỏi giờ.
:::

Hai con đường cắt nhau trên mặt đất thì có ngã tư, và ta đứng vào đó được. Hai vệt trắng cắt nhau trên trời, vậy mà chẳng có chỗ nào như thế. Phải viết một con đường trên trời ra sao để nhìn vào là biết chính xác điều đó?

## Một điểm, một mũi tên và một chiếc đồng hồ

Đài thiên văn có máy bộ đàm, và mỗi phi công cho biết mình đang ở đâu, bay thế nào. Với mỗi máy bay, giáo sư ghi ba con số: bao nhiêu kilômét về phía đông, bao nhiêu kilômét về phía bắc, và độ cao tính bằng kilômét. Gốc tọa độ đặt ở đài thiên văn, còn thời gian $t$ tính bằng phút.

$$A:\ (0;0;9)+t\,(12;5;0)\qquad\qquad B:\ (9;-26;10)+t\,(5;12;0)$$

Ở mỗi máy bay, bộ số thứ nhất là một **điểm**. Điểm ấy cho biết máy bay ở đâu vào lúc 0 phút. Bộ số thứ hai là một vector, gọi là **vector chỉ phương**. Vector ấy cho biết mỗi phút phải cộng thêm bao nhiêu. Sau $t$ phút, máy bay đã đi bước dời ấy $t$ lần. Cho $t$ chạy qua mọi số thực, cả tới lẫn lui, ta được mọi điểm của đường thẳng. Vậy một đường thẳng không có điểm cuối chỉ cần một điểm và một mũi tên:

$$\mathbf x=\mathbf p+t\,\mathbf v,\qquad \mathbf v\neq\mathbf 0$$

Mũi tên ấy không được là $\mathbf 0$, vì khi đó máy bay sẽ đứng yên một chỗ mãi mãi, và ta chỉ có một điểm chứ không có đường thẳng. Số $t$ gọi là **tham số**. Ở đây tham số là chiếc đồng hồ.

| Thời gian | Máy bay A | Máy bay B |
|---:|---|---|
| 0 phút | $(0;0;9)$ | $(9;-26;10)$ |
| 1 phút | $(12;5;9)$ | $(14;-14;10)$ |
| 2 phút | $(24;10;9)$ | $(19;-2;10)$ |
| 3 phút | $(36;15;9)$ | $(24;10;10)$ |
| 4 phút | $(48;20;9)$ | $(29;22;10)$ |

![Hình 2. Bản đồ nhìn từ trên xuống. Số bên mỗi chấm là số phút.](figs/02-vi.svg)

Trên bản đồ, cả hai vệt đều đi qua chỗ cách đài 24 kilômét về phía đông và 10 kilômét về phía bắc. Nhưng A đến đó sau 2 phút, còn B sau 3 phút. Vậy họ không đến cùng lúc. Họ cũng chẳng ở cùng độ cao, vì A bay ở 9 kilômét, B ở 10 kilômét. Oliver đã nhìn bầu trời như nhìn một tấm bản đồ, mà bản đồ thì không có độ cao. Hai máy bay gần nhau nhất sau 2,5 phút. Khi ấy A ở $(30;12{,}5;9)$, B ở $(21{,}5;4;10)$, và mũi tên nối hai máy bay, $(8{,}5;8{,}5;-1)$, dài hơn 12 kilômét.

![Hình 3. Vẫn hai đường bay ấy nhìn từ bên cạnh. Vệt này đi phía trên vệt kia. Số bên mỗi chấm là số phút: phút thứ 3 nằm ngay trên phút thứ 2.](figs/03-vi.svg)

Có hai câu hỏi khác nhau, không được lẫn lộn. Hai *đường thẳng* có điểm chung không? Muốn biết, ta cho mỗi đường một đồng hồ riêng, $t$ và $s$, rồi tìm xem có cặp thời điểm nào cho cùng một chỗ hay không. Phía đông cho $12t=9+5s$, phía bắc cho $5t=-26+12s$. Để $s$ biến mất, ta nhân phương trình đầu với 12 và phương trình sau với 5:

$$144t=108+60s,\qquad25t=-130+60s$$

Trừ hai phương trình cho nhau thì được $119t=238$, vậy $t=2$, rồi từ $24=9+5s$ suy ra $s=3$. Không còn cặp thời điểm nào khác. Mà vào hai thời điểm ấy thì độ cao là 9 và 10, nên không có điểm chung. Còn hai *máy bay* có gặp nhau không? Muốn thế, hai đường phải có điểm chung, và hai phi công còn phải đến đó cùng một lúc.

## Hai đường thẳng có thể nằm thế nào

Trong không gian, hai đường thẳng khác phương mà không có điểm chung gọi là hai đường thẳng **chéo nhau**. Con đường và cây cầu vượt phía trên là hai đường chéo nhau. Trên một mặt giấy thì không thể có chuyện này, vì ở đó hai đường khác phương luôn cắt nhau. Tất cả có bốn trường hợp:

| Hai đường thẳng | Phương | Điểm chung | Ví dụ |
|---|---|---|---|
| Cắt nhau | Khác phương | Một | Hai con phố ở ngã tư |
| Song song | Cùng phương | Không có | Hai thanh ray đường tàu |
| Trùng nhau | Cùng phương | Mọi điểm | Một con đường có hai tên |
| Chéo nhau, chỉ có trong không gian | Khác phương | Không có | Con đường và cây cầu phía trên |

![Hình 4. Bốn trường hợp của hai đường thẳng. Trường hợp thứ tư cần có không gian.](figs/04-vi.svg)

Riêng hàng thứ ba phải cẩn thận. Đường bay của A cũng có thể viết là $(24;10;9)+t\,(24;10;0)$. Điểm xuất phát khác, mũi tên dài gấp đôi, thế mà vẫn là đường thẳng ấy. Chỉ có chiếc đồng hồ bắt đầu vào lúc khác và chạy theo nhịp khác. Vậy hai cách viết trông khác nhau vẫn có thể là cùng một đường thẳng.

## Đường thẳng là một phương trình

Trên bản đồ còn có một con đường mòn thẳng đi ngang qua chân đồi, $(1;3)+t\,(2;-1)$. Ở đây $x=1+2t$ và $y=3-t$. Alice lấy số thứ nhất cộng hai lần số thứ hai, và chiếc đồng hồ biến mất:

$$x+2y=(1+2t)+2\,(3-t)=7$$

Vậy điểm nào của đường mòn cũng có $x+2y=7$. Ngược lại, lấy một điểm bất kỳ có $x+2y=7$. Người đi trên đường mòn đến điểm ấy vào lúc nào? Từ $y=3-t$ suy ra $t=3-y$. Vào lúc đó, số thứ nhất của đường mòn là $1+2t=1+2(3-y)=7-2y$, đúng bằng $x$ của điểm ta lấy. Vậy điểm ấy nằm trên đường mòn. Đường mòn và phương trình có đúng những điểm như nhau. Vế trái là tích vô hướng của $\mathbf n=(1;2)$ với $(x;y)$. Tích vô hướng của hai mũi tên bằng 0 khi chúng vuông góc với nhau, và ở đây $\mathbf n\cdot(2;-1)=2-2=0$. Vì thế bước đi dọc đường mòn không làm $x+2y$ thay đổi, và biểu thức ấy mãi mãi bằng 7. Mũi tên $\mathbf n$ vuông góc với đường mòn, gọi là **vector pháp tuyến** của đường mòn.

![Hình 5. Đường mòn x + 2y = 7 và vector pháp tuyến (1; 2).](figs/05-vi.svg)

## Cây bút chì đứng trên tờ giấy

Lúc ấy mưa thật bắt đầu rơi, và ba người vào trong nhà. Phía trên cầu thang của đài thiên văn có một mái kính nghiêng, phẳng như tờ giấy. Mái dừng lại ở bức tường, nhưng ta có thể tưởng tượng mái rộng ra mãi. Một bề mặt phẳng lì, trải mãi không có mép, gọi là **mặt phẳng**.

Có thể tả một mặt phẳng bằng hai cây bút mực. Đặt hai cây bút nằm trên tờ giấy, cùng bắt đầu từ một điểm $\mathbf p$ và không cùng phương. Đó là hai mũi tên $\mathbf u$ và $\mathbf v$. Với $\mathbf p+s\,\mathbf u+t\,\mathbf v$, ta đến được mọi điểm của tờ giấy. Nếu hai cây bút mực nằm trên cùng một đường thẳng, ta chỉ đến được các điểm của đường thẳng ấy.

Nhưng chỉ một cây bút chì cũng đủ, nếu bút đứng vuông góc trên tờ giấy. Mọi mũi tên nằm trong tờ giấy đều vuông góc với cây bút chì ấy. Đó là vector pháp tuyến $\mathbf n$ của mặt phẳng. Điểm $\mathbf x$ nằm trong mặt phẳng khi và chỉ khi mũi tên từ $\mathbf p$ đến $\mathbf x$ vuông góc với $\mathbf n$:

$$\mathbf n\cdot(\mathbf x-\mathbf p)=0$$

![Hình 6. Hai cách giữ một mặt phẳng: hai cây bút mực nằm trong mặt phẳng, hoặc một cây bút chì đứng vuông góc.](figs/06-vi.svg)

Mái kính tựa trên ba điểm $(3;0;0)$, $(0;2;0)$ và $(0;0;1)$, tính bằng mét. Đó là mặt phẳng

$$2x+3y+6z=6$$

Cả ba điểm đều khớp: $2\cdot3=6$, $3\cdot2=6$ và $6\cdot1=6$. Ba con số đứng trước, $(2;3;6)$, là một vector pháp tuyến. Hai mũi tên nằm trong mái là $(-3;2;0)$ và $(-3;0;1)$, tích vô hướng của chúng với $(2;3;6)$ là $-6+6=0$ và $-6+6=0$. Mọi mũi tên khác nằm trong mái đều là tổ hợp tuyến tính của hai mũi tên này, nên tích vô hướng với $(2;3;6)$ cũng bằng 0.

Trong không gian, nếu ba con số đứng trước không cùng bằng 0 thì một phương trình như thế luôn là một mặt phẳng chứ không bao giờ là đường thẳng. Lấy $\mathbf p$ là một điểm khớp với phương trình, thì phương trình nói rằng $\mathbf n\cdot\mathbf x$ bằng $\mathbf n\cdot\mathbf p$, và ta lại gặp cây bút chì đứng thẳng ấy. Ngay cả $x+2y=7$ cũng là một mặt phẳng trong không gian. Phương trình không nhắc đến độ cao $z$, nên $z$ là bao nhiêu cũng được, và trên con đường mòn mọc lên một bức tường. Muốn có một đường thẳng trong không gian, ta cần hai phương trình như thế cùng lúc, tức là hai mặt phẳng cắt nhau.

## Từ đèn đến mái kính bao xa?

Bên ngoài, trên một cái cột cao hơn mái có ngọn đèn thắp sáng để đêm tối người ta còn biết đường tìm đến đài thiên văn. Đèn ở điểm $(1;1;1)$. Oliver muốn biết đèn cách mặt kính bao xa, vì tay cậu vẫn còn cầm ô. Cậu thay tọa độ của điểm vào phương trình. Vế trái được $2+3+6=11$, trong khi vế phải của mái kính là 6. Cậu bèn nói đèn cách mái 5 mét.

Ai nhìn cũng thấy chưa đến một mét. Phương trình của mái kính còn có thể viết là $4x+6y+12z=12$, và cũng phép tính ấy lại cho 10. Vậy 5 không thể là khoảng cách. Con số ấy phụ thuộc vào độ dài của vector pháp tuyến.

Đường ngắn nhất từ đèn đến mặt kính đi theo hướng pháp tuyến, vì mọi đường đi thẳng khác tới mặt kính đều là cạnh huyền của một tam giác vuông. Vậy ta lấy mũi tên từ một điểm của mái đến ngọn đèn, rồi tìm bóng của mũi tên ấy, tức hình chiếu, trên phương pháp tuyến. Từ $(3;0;0)$, mũi tên ấy là $(-2;1;1)$. Độ dài hình chiếu bằng tích vô hướng của mũi tên với $(2;3;6)$, chia cho độ dài của $(2;3;6)$:

$$\frac{2\cdot(-2)+3\cdot1+6\cdot1}{\sqrt{2^2+3^2+6^2}}=\frac{5}{7}\approx0{,}71$$

![Hình 7. Mái kính trong không gian và khi nhìn từ bên cạnh. Khoảng cách đo theo hướng pháp tuyến.](figs/07-vi.svg)

Đèn cách mặt kính 71 xentimét. Số 5 ở trên tử chính là số 5 của Oliver. Tích vô hướng của $\mathbf n$ với mũi tên từ $\mathbf p$ đến $\mathbf q$ là $\mathbf n\cdot\mathbf q-\mathbf n\cdot\mathbf p$, và với ngọn đèn $\mathbf q$ thì đó là $11-6$. Cậu chỉ quên chia cho 7. Với phương trình nhân đôi, ta được $10/14$, vẫn là số ấy.

Nhiều chương trình vẽ căn phòng trên màn hình tính toán bằng đường thẳng và mặt phẳng. Tia sáng là một đường thẳng, bức tường là một mặt phẳng, và chương trình tìm số $t$ mà tại đó tia sáng chạm vào tường. Còn ở các đài kiểm soát không lưu, người và máy hỏi đường bay của mọi máy bay đúng hai câu trong truyện này: ở đâu và vào lúc nào.

## Con đường đã đi

![Hình 8. Từ hai vệt trắng đến khoảng cách tới mái kính.](figs/08-vi.svg)

Mưa gõ trống trên mặt kính, còn Oliver đem cái nồi ra hứng một chỗ dột. Alice đọc to cho át tiếng mưa:

::: {.verse}
**Cách giữ một đường thẳng**

| Một nơi đứng, một mũi tên,
|     Đồng hồ xuôi ngược: vẽ nên con đường.
| Phố và cầu chẳng chung phương,
|     Chéo nhau, đi mãi, vẫn nhường nhau qua.
|
| Hai cây bút mực nằm ra,
|     Khác phương thì tới đâu mà chẳng xong.
| Bút chì đứng một mình trông,
|     Bút nghiêng là mặt phẳng cùng nghiêng theo.
|
| Đèn cao, cột đứng cheo leo,
|     Đường về mái kính phải theo bút chì.
| Được năm, chớ vội ghi gì:
|     Bút dài những bảy, vậy thì phải chia.
:::

Trên đường xuống đồi, Alice vẫn nghĩ về cây bút chì. Nếu ai đó cho ta hai cây bút mực nằm trên tờ giấy, hẳn phải có một cây bút chì đứng vuông góc với cả hai. Nhìn thì thấy rồi. Nhưng tính ra cây bút ấy bằng cách nào? Giáo sư bảo chuyện ấy cần một cái tuốc nơ vít, và cái bàn trong phòng làm việc của ông đã chờ tuốc nơ vít từ lễ Phục sinh.

## Bí mật toán học

> **Đường thẳng** trong $\mathbb R^2$ hoặc $\mathbb R^3$: mọi điểm $\mathbf x=\mathbf p+t\,\mathbf v$, trong đó $\mathbf v\neq\mathbf 0$ và $t$ chạy qua mọi số thực.
>
> **Hai đường thẳng** cắt nhau, song song, trùng nhau, hoặc, trong $\mathbb R^3$, **chéo nhau**.
>
> **Mặt phẳng** trong $\mathbb R^3$: mọi điểm $\mathbf p+s\,\mathbf u+t\,\mathbf v$, trong đó không vector nào trong $\mathbf u$, $\mathbf v$ là bội của vector kia.
>
> **Mặt phẳng theo vector pháp tuyến:** mọi điểm $\mathbf x$ thỏa $\mathbf n\cdot(\mathbf x-\mathbf p)=0$, trong đó $\mathbf n\neq\mathbf 0$. Viết ra là $ax+by+cz=d$, với $\mathbf n=(a;b;c)$ và $d=\mathbf n\cdot\mathbf p$. Trong $\mathbb R^2$, $ax+by=d$ là một đường thẳng.
>
> **Khoảng cách** từ điểm $\mathbf q$ đến mặt phẳng ấy: $\dfrac{|\mathbf n\cdot\mathbf q-d|}{\|\mathbf n\|}$.

Chữ $\mathbf x$ chỉ một điểm bất kỳ của đường thẳng hay mặt phẳng, còn $\mathbf p$ là một điểm đã biết. Hai vạch đôi $\|\ \|$ là độ dài của mũi tên. Hai vạch đơn bỏ đi dấu trừ, dấu này xuất hiện khi $\mathbf q$ nằm ở phía bên kia mặt phẳng. Sách phổ thông thường chuyển $d$ sang vế trái và viết $ax+by+cz+d=0$, nên $d$ ở đó trái dấu với $d$ ở đây.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đường thẳng | Một nơi đứng, một mũi tên, một chiếc đồng hồ | Viết cả con đường bằng hai bộ số |
| Hai đường chéo nhau | Con đường và cây cầu phía trên | Biết rằng chỗ cắt trên bản đồ có thể không có thật trong không gian |
| Mặt phẳng với hai mũi tên | Hai cây bút mực trên tờ giấy | Đến được mọi điểm của mặt phẳng |
| Vector pháp tuyến | Cây bút chì đứng vuông góc | Giữ mặt phẳng bằng một mũi tên và thử xem một điểm có nằm trong đó không |
| Khoảng cách đến mặt phẳng | Đường đi thẳng theo cây bút chì | Đo từ một điểm đến mặt phẳng, nhớ chia cho độ dài vector pháp tuyến |

## Thử nghĩ xem

1. Điểm $(7;0;1)$ có nằm trên đường thẳng $(1;3;1)+t\,(2;-1;0)$ không? Còn điểm $(3;3;1)$ thì sao?
2. Giả sử cả hai máy bay đều bay ở độ cao 9 kilômét, còn mọi thứ khác giữ nguyên. Khi ấy hai đường bay có cắt nhau không? Hai máy bay có đâm vào nhau không?
3. Hai mặt phẳng có vector pháp tuyến là $(1;2;2)$ và $(2;4;4)$. Vị trí tương đối của chúng ra sao?

::: {.answers}
**Lời giải.** 1. Điểm thứ nhất thì có, với $t=3$: $1+2\cdot3=7$, $3-3=0$, còn độ cao vẫn là 1. Điểm thứ hai thì không. Thành phần đầu đòi $t=1$, nhưng khi đó thành phần thứ hai là 2. 2. Hai đường bay cắt nhau tại $(24;10;9)$. Hai máy bay không đâm vào nhau, vì A đến đó sau 2 phút còn B sau 3 phút. 3. Vector pháp tuyến thứ hai gấp đôi vector thứ nhất, nên hai cây bút chì cùng chỉ một hướng. Hai mặt phẳng song song với nhau, hoặc trùng nhau.
:::

## Ghi chú lịch sử

**Ba trăm mét không khí.** Những người canh giữ bầu trời không chờ đến khi hai máy bay ở cùng một điểm. Sổ tay dành cho kiểm soát viên không lưu ở Hoa Kỳ có quy định riêng cho hai chuyến bay theo thiết bị mà đường bay có thể cắt nhau. Hai máy bay ấy phải bay ở hai độ cao khác nhau. Đến độ cao $41\,000$ feet, khoảng cách ấy thường là 1000 feet, tức khoảng 300 mét. Cao hơn nữa thì là 2000 feet. Vệt này đi phía trên vệt kia, còn trên bản đồ ta thấy một dấu cộng. Khi ấy hai đường bay chéo nhau: chúng khác phương và không có điểm chung.

*Nguồn: Federal Aviation Administration, Order JO 7110.65, Air Traffic Control, chương 4, mục 5.*
