---
title: Cả đường cong từ một điểm
form: 2
quote: "Mẩu dưới mũ đinh chúng tôi xin chừa lại. Ăn vào tanh mùi đồng."
by: "Lũ chuột, trong thư gửi cửa hiệu"
---

Lũ chuột bắt đầu từ những đường cong đắt tiền nhất. Bà chủ cửa hiệu là người sao chép đường cong. Bà cất các bản vẽ gốc trong căn phòng lạnh phía sau, mỗi bản treo trên một cây đinh đồng, ai cần đường nào thì bà chép cho một bản: thợ làm mũ, thợ đóng thuyền, có lần cả một ông đang xây nhà cho hươu cao cổ. Chỉ một mùa đông, chuột gặm sạch các bản vẽ, gặm tới sát chân đinh thì thôi. Dưới mỗi mũ đinh còn một mẩu giấy tròn to bằng hạt đậu. Chú mèo đen Euclid được gửi sang đây từ đầu mùa để canh chuột. Lúc này chú ngồi dưới cây đinh cuối cùng, không nhìn ai, và trông béo hẳn ra.

Sáng hôm ấy giáo sư Abel cùng Alice và Oliver đến cửa hiệu, dưới nách ông cắp một chiếc loa kèn của máy hát. Hai đầu loa còn tốt, nhưng khúc giữa móp như vừa có ai ngồi lên. Bác thợ thiếc nói chưa thấy bản vẽ thì chưa cầm búa. Người sao chép tìm đúng cây đinh, gỡ mẩu giấy xuống, đặt lên bàn. Giữa mẩu giấy có một lỗ đinh, chạy qua lỗ là một nét chì ngắn hơn thân con ruồi.

Trong một điểm của đường cong thì giấu được bao nhiêu phần của đường cong ấy?

## Nhìn qua kính lúp

Trước hết bà kể bản vẽ cũ được dựng ra sao. Chiếc loa nằm ngang, trục $x$ chạy dọc chính giữa. Đường cong cho biết bán kính của loa ở từng chỗ. Theo cả hai chiều, một đơn vị là mười xentimét. Cây đinh đóng ở $x=0$. Đầu hẹp, chỗ gắn kim, ở $x=-2$, còn miệng loa ở $x=1$.

![Hình 1. Chiếc loa kèn, bức tường sau mùa đông, và nét chì trên một mẩu giấy còn sót.](figs/01-vi.svg)

Rồi bà đặt kính lúp lên mẩu giấy và bắt đầu đọc. Nét chì đi qua lỗ đinh ở độ cao $1$, vậy chỗ ấy loa có bán kính mười xentimét. Nét chì đi lên với độ dốc $1$. Độ dốc này chính là đạo hàm ở Chương 7. Càng sang phải nét chì càng dốc: nếu cứ tăng đều như ở đây thì đi hết một đơn vị, độ dốc thêm $1$. Đó là đạo hàm của độ dốc, tức đạo hàm cấp hai. Bà gọi nó là **độ uốn**. Độ uốn cũng đổi, và cứ tăng đều như ở đây thì đi một đơn vị nó lại thêm $1$. Con số $1$ này là đạo hàm cấp ba.

Con số cuối này, cả phòng chỉ mình bà nhìn ra. Bà bảo chỉ cần kiên nhẫn, và ăn trưa cho tử tế. Bà đọc được cả thảy tám số, số nào cũng là $1$, rồi ghi năm số đầu lên một mảnh giấy:

$$\text{độ cao }1,\quad\text{độ dốc }1,\quad\text{độ uốn }1,\quad\text{số thứ ba }1,\quad\text{số thứ tư }1.$$

Những số này bà từng gặp. Có một số $e$, khoảng $2{,}718$, và đường cong $e^x$ vẽ các lũy thừa của nó có đạo hàm bằng chính nó. Vậy tại $x=0$, độ cao và mọi đạo hàm của đường này đều bằng $1$. (Chương 16 sẽ chứng minh, ở đây ta tạm tin.) Nhưng để làm việc thì bà chỉ cần mảnh giấy ghi số.

## Một vạch ngang, một vạch dốc và một chỗ nhầm

Nếu chỉ dùng độ cao, bà vẽ được một vạch ngang, và chiếc loa thành một khúc ống máng. Thêm độ dốc thì được vạch dốc $1+x$, tức tiếp tuyến. Gần cây đinh, vạch này khá đúng. Nhưng tại $x=-1$ bán kính đã bằng $0$, loa tịt hẳn. Sang trái nữa thì bán kính còn nhỏ hơn $0$, bác thợ thiếc chẳng biết phải gõ từ phía nào.

Vậy phải đưa độ uốn vào. Cần thêm một mảnh mà vẫn giữ nguyên độ cao và độ dốc ở chỗ cây đinh. Mảnh $x^2$ làm được việc này: tại $x=0$ nó bằng $0$ và nằm ngang. Oliver thấy độ uốn là $1$ nên viết ngay $1+x+1\cdot x^2$, rồi xin luôn giấy để gói hàng. Alice thì tìm một chỗ để thử: cách cây đinh một xentimét về bên phải.

| Cách đinh 1 cm về bên phải, $x=0{,}1$ | Bán kính (cm) | Phần sai |
|---|---:|---:|
| Chiếc loa | 11,052 | |
| Vạch dốc $1+x$ | 11,000 | thiếu 0,052 |
| Bản của Oliver $1+x+x^2$ | 11,100 | thừa 0,048 |
| Với nửa bình phương, $1+x+\frac12x^2$ | 11,050 | thiếu 0,002 |

![Hình 2. Hai xentimét đầu tiên bên phải cây đinh, phóng to nhiều lần. Bản của Oliver cong quá tay, vạch dốc thì không cong. Bản có nửa bình phương bám sát chiếc loa.](figs/02-vi.svg)

Vạch dốc cong thiếu bao nhiêu thì bản của Oliver cong thừa gần bấy nhiêu. Lấy một nửa bình phương thì vừa, và lý do nằm ngay trong bình phương. Độ dốc của $x^2$ là $2x$, đi một đơn vị thì tăng $2$, nên $x^2$ có độ uốn $2$. Muốn độ uốn $1$ thì phải lấy một nửa.

Còn số thứ ba? Độ dốc của $x^3$ là $3x^2$, độ uốn là $6x$, đạo hàm cấp ba là $6$. Với $x^4$ cũng vậy: lần lượt là $4x^3$, $12x^2$, $24x$ rồi $24$. Bây giờ ta chỉ đọc những gì còn lại ở chỗ cây đinh, nơi $x=0$:

| Tại cây đinh | Độ cao | Độ dốc | Độ uốn | Số thứ ba | Số thứ tư |
|---|---:|---:|---:|---:|---:|
| $1$ | 1 | 0 | 0 | 0 | 0 |
| $x$ | 0 | 1 | 0 | 0 | 0 |
| $x^2$ | 0 | 0 | 2 | 0 | 0 |
| $x^3$ | 0 | 0 | 0 | 6 | 0 |
| $x^4$ | 0 | 0 | 0 | 0 | 24 |

Mỗi lũy thừa lên tiếng đúng một lần, ở mọi cột khác thì im. Trước lượt của mình, đạo hàm vẫn còn thừa số $x$, mà ở chỗ cây đinh thì $x$ bằng $0$. Sau lượt của mình thì chẳng còn gì để lấy đạo hàm. Nhờ vậy không mảnh nào quấy rầy mảnh nào: ta chọn mảnh $x^3$ cho vừa số thứ ba, còn các số đứng trước vẫn giữ nguyên.

::: {.verse}
**Phỏng vấn ngài x mũ ba**

| Hỏi cao, ngài chẳng đáp.
|     Hỏi dốc, ngài làm thinh.
| Hỏi uốn, ngài vẫn ngáy
|     Khò khò có một mình.
|
| Đến số thứ ba: "Sáu!"
|     Ngài đáp, rồi ngủ khì.
| Ngài mũ tư: "Hăm bốn!"
|     Ngoài ra chẳng nói gì.
:::

Số mà $x^4$ nói ra là $4\cdot3\cdot2\cdot1=24$, vì mỗi lần lấy đạo hàm lại có một thừa số rơi xuống. Tích này viết là $4!$, và lũy thừa $x^k$ nói ra số $k!$. Vì thế ta chia cho nó. Từ các số $1$, $1$, $1$, $1$, $1$ ta có bản chép

$$1+x+\frac{x^2}{2}+\frac{x^3}{6}+\frac{x^4}{24}.$$

Đây là một **đa thức Taylor**. Bản chép $T_n$ dùng độ cao và $n$ đạo hàm đầu tiên. Với đường cong $f$ và cây đinh ở $0$, nó là

$$T_n(x)=f(0)+f'(0)\,x+\frac{f''(0)}{2!}x^2+\cdots+\frac{f^{(n)}(0)}{n!}x^n,$$

trong đó $f'$ là độ dốc, $f''$ là độ uốn, $f^{(n)}$ là đạo hàm cấp $n$. Tại cây đinh, bản chép có cùng độ cao và cùng $n$ đạo hàm đầu tiên với đường cong. Trong các đa thức bậc không quá $n$, chỉ có một đa thức như thế. Vì sao thì lát nữa Oliver sẽ giúp ta thấy. Nếu cây đinh ở $a$ chứ không ở $0$, ta thay $x$ bằng $x-a$, tức quãng đi tính từ cây đinh.

## Chiếc loa dài dần

Giờ thì vẽ được rồi. Muốn có bản tốt hơn, không phải làm lại từ đầu. Cứ giữ bản cũ và thêm một mảnh.

| Bản chép | Ở đầu kim | Tại $x=-1$ | Ở miệng loa |
|---|---:|---:|---:|
| $T_1$ | −10,0 | 0,0 | 20,0 |
| $T_2$ | 10,0 | 5,0 | 25,0 |
| $T_3$ | −3,3 | 3,3 | 26,7 |
| $T_5$ | 0,7 | 3,7 | 27,2 |
| $T_7$ | 1,3 | 3,7 | 27,2 |
| Chiếc loa | 1,4 | 3,7 | 27,2 |

Các số trong bảng là bán kính tính bằng xentimét. Đầu kim cách đinh hai đơn vị, miệng loa chỉ cách một đơn vị, nên đầu kim phải chờ lâu hơn mới đúng.

![Hình 3. Chiếc loa màu xám và bốn bản chép màu xanh. Dùng thêm số thì đoạn mà bản chép bám được chiếc loa lại dài ra.](figs/03-vi.svg)

Với $T_7$, bản vẽ sai chưa tới một milimét ở mọi chỗ, mà nét bút chì cũng dày chừng ấy. Bác thợ thiếc có bản vẽ để gõ, và cả chiếc loa ấy ra đời từ tám con số đọc trên một mẩu giấy.

## Thêm hai đơn hàng

Oliver vẫn chưa tin. Cậu quay lưng lại, vẽ một đường cong bí mật. Cậu chỉ tiết lộ đó là một đa thức bậc ba, rồi cho bà nhìn qua kính lúp tại $x=1$. Bà đọc được $1$, $3$, $6$, $6$. Bà chia cho $1$, $1$, $2$, $6$, gọi $u$ là quãng $x-1$ tính từ cây đinh, và viết

$$1+3u+3u^2+u^3=(1+u)^3=x^3.$$

Đúng là đường cong của Oliver, và lần này không phải "gần đúng". Hai đường trùng nhau ở mọi chỗ, đi xa cả cây số vẫn trùng. Lấy đa thức nào cũng vậy, thay $x=1+u$ rồi nhân ra, ta được một tổng các lũy thừa của $u$, và mỗi hệ số được một con số ở chỗ cây đinh cho biết. Cho nên hai đa thức bậc không quá $n$ có cùng các con số ấy thì là một, và một đa thức bậc không quá $n$ là bản chép $T_n$ của chính nó.

![Hình 4. Đường cong của Oliver màu xám, đinh đóng ở 1. Vạch dốc và cái bát đều rời khỏi đường cong. Bản có thêm số thứ ba thì trùng với nó.](figs/04-vi.svg)

Đơn hàng thứ hai là chiếc cầu trượt cho công viên, các số ở chỗ cây đinh là $1$, $1$, $2$, $6$, $24$. Chia cho $1$, $1$, $2$, $6$, $24$ thì được

$$1+x+x^2+x^3+x^4.$$

Nhưng chiếc cầu trượt lại là đường $\frac1{1-x}$. Càng gần bức tường ở $x=1$ nó càng dốc đứng, và ở phía sau tường nó trồi lên từ tít bên dưới.

| Bản chép | Tại $x=\frac12$ | Tại $x=2$ |
|---|---:|---:|
| $T_1$ | 1,5 | 3 |
| $T_2$ | 1,75 | 7 |
| $T_3$ | 1,875 | 15 |
| $T_4$ | 1,9375 | 31 |
| Cầu trượt | 2 | −1 |

![Hình 5. Chiếc cầu trượt màu xám. Từ cây đinh tới bức tường, thêm một số thì bản chép sát hơn, nhưng gần tường thì chỉ sát thêm từng chút. Sau bức tường, thêm số lại làm chúng sai thêm.](figs/05-vi.svg)

Tại $x=\frac12$, thêm một số thì phần sai giảm một nửa. Tại $x=2$, thêm một số thì phần sai lại lớn lên. Phần sai này có tên trong toán học: **phần dư** $R_n(x)$ là đường cong trừ bản chép, $f(x)-T_n(x)$. Với cầu trượt ta viết hẳn ra được. Nhân $T_3$ với $1-x$, gần như mọi thứ triệt tiêu:

$$(1+x+x^2+x^3)-(x+x^2+x^3+x^4)=1-x^4.$$

Chia cho $1-x$, ta thấy

$$\frac1{1-x}-T_3(x)=\frac{x^4}{1-x}.$$

Khi $x$ nhỏ, lũy thừa bốn bé tí, còn tại $x=2$ nó là $16$. Các lũy thừa của $x$ chỉ giảm dần về $0$ khi $x$ nằm giữa $-1$ và $1$, nên các bản chép của cầu trượt chỉ dùng được ở đó. Bản chép nào cũng được làm ngay ở chỗ cây đinh, còn nó đúng tới đâu lại là một câu hỏi khác. Với đa thức, nó đúng ở mọi chỗ. Với chiếc loa, muốn đúng xa bao nhiêu cũng được, miễn là dùng đủ nhiều số. Với cầu trượt, nó đúng chưa đầy một đơn vị về mỗi phía. Riêng điều nói về chiếc loa, ta mới chỉ thấy trong bảng. Lý do để dành cho truyện sau.

Tất cả những thứ này để làm gì? Một cái máy chỉ biết cộng và nhân thì không tính nổi $e^x$. Nhưng $T_7$ thì nó tính được. Nhiều chương trình máy tính vẫn tính các đường cong loại này bằng đa thức, quanh một cây đinh khéo chọn.

## Con đường đã đi

![Hình 6. Đường đi của truyện này. Đến cuối thì chia ba ngả.](figs/06-vi.svg)

::: {.verse}
**Bài ca của người sao chép**

| Độ cao: một vạch nằm ngang.
| Thêm vào độ dốc, vạch sang thế nghiêng.
| Uốn cong thì lại bám liền,
| Cứ thêm một số, thêm miền giống nhau.
|
| Khoan treo, hãy hỏi một câu:
| Bản này đúng được tới đâu thì ngừng?
:::

Tối hôm ấy chiếc máy hát lại hát. Euclid được trả về nhà cùng với cái loa, còn lũ chuột viết thư nói rằng xưa nay chúng vẫn quý chú.

Nhưng người sao chép đã bán bản vẽ kèm lời ghi "sai chưa tới một milimét", và bà biết điều đó chỉ vì chiếc loa cũ nằm ngay bên cạnh. Phần lớn khách của bà không có chiếc loa cũ nào cả. Khi không ai nhìn thấy đường cong thật thì làm sao biết bản chép có thể sai tới đâu?

## Bí mật toán học

> **Đa thức Taylor:** cho $f$ có $n$ đạo hàm tại $a$. Khi đó $T_n(x)=\sum_{k=0}^{n}\dfrac{f^{(k)}(a)}{k!}(x-a)^k$. Ở đây $f^{(0)}$ là $f$, và $0!=1$.
>
> **Đặc điểm:** $T_n$ là đa thức duy nhất bậc không quá $n$ thỏa mãn $T_n^{(k)}(a)=f^{(k)}(a)$ với $k=0,1,\ldots,n$.
>
> **Thêm một bước:** $T_{n+1}(x)=T_n(x)+\dfrac{f^{(n+1)}(a)}{(n+1)!}(x-a)^{n+1}$, nếu đạo hàm này tồn tại.
>
> **Đa thức:** nếu $f$ là đa thức bậc không quá $n$ thì $T_n=f$.
>
> **Phần dư:** $R_n(x)=f(x)-T_n(x)$.

Dấu $\sum$ bảo ta cộng các mảnh ứng với $k=0,1,2$ và tiếp tục cho tới $n$. Phải nói "không quá $n$" vì bậc có thể nhỏ hơn. Với đường sóng $\sin x$, các số tại $0$ là $0,1,0,-1,0,1,0,-1$, cứ cách một mảnh lại thiếu một mảnh, nên $T_4$ trùng với $T_3=x-\frac{x^3}6$. Bậc của nó là $3$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Các số ở chỗ cây đinh | Mẩu giấy bằng hạt đậu dưới kính lúp | Tả đường cong ở gần một chỗ bằng vài con số |
| $x^k$ nói ra số $k!$ | Ngài x mũ ba chỉ thức dậy một lần | Biết phải chia cho bao nhiêu |
| $T_n$ | Chiếc loa dài dần theo từng mảnh | Thay một đường cong khó bằng một đa thức |
| $T_n=f$ với đa thức | Đường cong bí mật của Oliver | Viết lại một đa thức quanh một cây đinh khác |
| $R_n$ | Cầu trượt và bức tường | Nhớ rằng bản chép có thể sai |

## Thử nghĩ xem

1. Một đường cong có tại cây đinh $0$ độ cao $5$, độ dốc $0$ và độ uốn $4$. $T_2$ là gì, và ở gần đinh đường cong trông ra sao?
2. Oliver lại lấy đường $x^3$, nhưng lần này đóng đinh ở $0$. Người sao chép đọc được những số nào, và $T_1$, $T_2$, $T_3$ là gì?
3. Bản chép $T_5$ tốt hơn $T_2$. Vì sao nó vẫn giữ nguyên độ cao, độ dốc và độ uốn của $T_2$ ở chỗ cây đinh?

::: {.answers}
**Lời giải.** 1. $T_2=5+0\cdot x+\frac42x^2=5+2x^2$. Ở gần đinh, đường cong là một cái bát nhỏ, đáy bát ở độ cao $5$. 2. Bà đọc được $0$, $0$, $0$, $6$. Vậy $T_1=0$ và $T_2=0$: một vạch nằm sát đất. Còn $T_3=\frac66x^3=x^3$ là cả đường cong. 3. $T_5$ là $T_2$ thêm ba mảnh chứa $x^3$, $x^4$ và $x^5$. Tại cây đinh, ba mảnh này có độ cao $0$, độ dốc $0$ và độ uốn $0$, vì sau hai lần lấy đạo hàm vẫn còn thừa số $x$.
:::

## Ghi chú lịch sử

**Một câu nói trong quán cà phê.** Brook Taylor công bố kết quả của mình năm 1715, trong cuốn sách về các số gia. Nhưng trước đó ông đã nhắc tới nó trong thư gửi John Machin đề ngày 26 tháng 7 năm 1712. Trong thư ông kể ý tưởng này đến từ một nhận xét của Machin ở quán cà phê Child. James Gregory, Newton, Leibniz, Johann Bernoulli và de Moivre mỗi người cũng tự tìm ra một dạng của nó. Suốt hơn năm mươi năm ít ai thấy hết giá trị của kết quả này, cho tới khi Lagrange viết năm 1772 rằng đó là nguyên lý cơ bản của phép tính vi phân. Tên gọi "chuỗi Taylor" xuất hiện lần đầu ở Lhuilier năm 1786, khi Taylor đã mất hơn nửa thế kỷ.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Brook Taylor", MacTutor.*
