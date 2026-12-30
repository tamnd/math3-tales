---
title: Bác Edmund đếm thỏ
form: 2
quote: "Công thức này hay lắm. Tính đủ mọi con, chỉ quên mất tôi, mà tôi thì đang đói."
by: "Con cáo, bên cái lỗ dưới bờ rào"
---

Trang đầu cuốn sổ của bác Edmund ghi một đôi thỏ. Trang thứ hai vẫn ghi một đôi, và bác vẽ thêm một cây bắp cải bên cạnh cho đỡ trống. Trang thứ ba ghi hai đôi, còn từ sau trang thứ sáu thì không thấy cây bắp cải nào nữa.

Từ tháng Ba đến giờ, mỗi tháng bác viết một trang, và bác đã nhận ra một quy luật. Một đôi thỏ cần một tháng để lớn. Từ đó tháng nào đôi ấy cũng sinh một đôi thỏ con. Đến nay chưa con nào chết. Con mèo ngồi ở cổng nghe chuyện chăm chú quá mức, làm bác Edmund không yên tâm chút nào.

"Giờ tôi phải biết đến tháng Hai có bao nhiêu đôi," bác nói. "Tức là trang mười hai. Tôi còn phải đóng chuồng."

Oliver trả lời được ngay. Một đôi đẻ ra một đôi, vậy mỗi tháng số thỏ gấp đôi, gấp đôi mười một lần thì được $2^{11}=2048$ đôi. Cậu lấy bút chì, bắt đầu viết đơn đặt 2048 cái chuồng. Cậu tính có đúng không, và cỗ máy của giáo sư Abel có tính được đúng hơn không?

![Hình 1. Sáu tháng đầu. Thỏ nhỏ là những đôi còn non, thỏ lớn là những đôi đã trưởng thành.](figs/01-vi.svg)

::: {.verse}
**Sổ thỏ của bác Edmund**

| Tháng Ba thỏ có một đôi,
|     Ngồi nhai bắp cải, ngó trời, thong dong.
| Tháng Tư vẫn thế, chẳng đông.
|     Tháng Năm hai cặp, vẫn không chật nhà.
| Sáu thì đã nở thành ba,
|     Bảy là năm cặp, chạy ra bờ rào.
| Tám thì tám cặp ào ào,
|     Một nương bắp cải hôm nào còn đâu!
:::

## Tháng này đôi nào sinh con?

Số thỏ không gấp đôi, vì những đôi còn non chỉ biết ngồi ăn. Hãy xem lại các trang sổ.

| Tháng thứ | Đôi non | Đôi trưởng thành | Tất cả |
|---:|---:|---:|---:|
| 1 | 1 | 0 | 1 |
| 2 | 0 | 1 | 1 |
| 3 | 1 | 1 | 2 |
| 4 | 1 | 2 | 3 |
| 5 | 2 | 3 | 5 |
| 6 | 3 | 5 | 8 |

Tháng sau sẽ có những đôi nào? Trước hết là tất cả những đôi đang có. Thêm vào đó là lứa mới, mỗi đôi hiện đã trưởng thành sinh một đôi, mà các đôi trưởng thành chính là những đôi đã có mặt từ tháng trước. Vậy quy luật là:

$$\text{tháng sau}=\text{tháng này}+\text{tháng trước}$$

Một quy luật tính mỗi số từ những số đứng trước nó gọi là một **hệ thức truy hồi**. Hệ thức này cho $1;1;2;3;5;8;13;21;34;55;89;144$. Đó là **dãy Fibonacci**, và ta viết $F_k$ cho số của tháng thứ $k$. Đến tháng Hai sẽ có $144$ đôi, vậy Oliver đặt thừa 1904 cái chuồng.

![Hình 2. Cách gấp đôi của Oliver và quy luật của bác Edmund trong tám tháng đầu.](figs/02-vi.svg)

Chỉ cần mười một phép cộng nhỏ là tìm ra. Nhưng nếu có người hỏi tháng thứ $100$ thì ta muốn có cách nào khá hơn, và ta cũng muốn biết đàn thỏ lớn nhanh cỡ nào.

## Hai con số trong một mũi tên

Máy của giáo sư Abel nhân một mũi tên với một ma trận. Quy luật của đàn thỏ trông không giống thế, vì quy luật cần hai số cũ mà chỉ cho một số mới. Cách gỡ là ghi hai tháng vào cùng một mũi tên, tháng này ở trên, tháng trước ở dưới. Cỗ máy có hai việc. Ở trên thì ghi tổng. Ở dưới thì chép lại con số vừa nằm ở trên, để khỏi quên:

$$M=\begin{pmatrix}1&1\\1&0\end{pmatrix},\qquad M\begin{pmatrix}\text{này}\\\text{trước}\end{pmatrix}=\begin{pmatrix}\text{này}+\text{trước}\\\text{này}\end{pmatrix}$$

![Hình 3. Một vòng tay quay. Tổng lên hàng trên, số ở hàng trên lúc trước chuyển xuống hàng dưới.](figs/03-vi.svg)

Ở tháng thứ $1$ mũi tên là $(1;0)$, vì tháng trước đó chưa có thỏ. Rồi đến $(1;1)$, $(2;1)$, $(3;2)$, $(5;3)$ và cứ thế. Sau $k-1$ vòng, số ở trên là $F_k$. Cả lịch sử của trại thỏ chỉ là một ma trận dùng đi dùng lại, mà gặp thứ ấy thì ta biết phải làm gì. Ta tìm các vector riêng, tức là những mũi tên giữ nguyên đường thẳng của mình, và tìm các trị riêng, tức là những con số mà chúng được nhân với.

## Hai con số của trại thỏ

Vết của $M$ là $1$, định thức là $1\cdot0-1\cdot1=-1$, nên phương trình đặc trưng là $\lambda^2-\lambda-1=0$. Theo công thức nghiệm (xem mục 8.2), ta lấy một nửa của vết là $\tfrac12$, rồi cộng và trừ căn bậc hai của $\tfrac14+1=\tfrac54$, tức là $\tfrac12\sqrt5$:

$$\varphi=\frac{1+\sqrt5}2\approx1{,}618,\qquad\psi=\frac{1-\sqrt5}2\approx-0{,}618$$

Số thứ nhất là **tỷ lệ vàng** $\varphi$ nổi tiếng (đọc là "phi"), số thứ hai ký hiệu là $\psi$ (đọc là "psi"). Để tìm vector riêng, hãy thử một mũi tên $(x;1)$. Cỗ máy biến mũi tên ấy thành $(x+1;\,x)$. Ở hàng dưới, số $1$ đã thành $x$, vậy chỉ có thể là gấp $x$ lần. Thế thì ở hàng trên, $x+1$ phải bằng $x$ lần $x$. Đó lại chính là phương trình của ta, nên $x$ là $\varphi$ hoặc $\psi$, và hai vector riêng là $(\varphi;1)$ và $(\psi;1)$.

Với trại thỏ thì điều này nghĩa là gì? Nếu tháng này đúng bằng $\varphi$ lần tháng trước thì tháng sau cũng bằng $\varphi$ lần tháng này, và cứ thế mãi. Số $\varphi$ là nhịp tăng đều đặn của một đàn thỏ như vậy. Không trại nào khởi đầu đúng như thế được. Số đôi thỏ là số nguyên, nên tháng này chia cho tháng trước phải ra phân số, mà $\varphi$ thì không phải là phân số, vì $\sqrt5$ không phải là phân số.

Nhưng khởi đầu nào cũng tách được theo hai vector riêng. Với trang sổ đầu tiên, $(1;0)$, ta lấy $c$ lần $(\varphi;1)$ và $d$ lần $(\psi;1)$. Hàng dưới cho $c+d=0$, nên $d=-c$. Hàng trên cho $c\varphi-c\psi=1$, mà $\varphi-\psi=\sqrt5$, vậy $c=1/\sqrt5$:

$$\begin{pmatrix}1\\0\end{pmatrix}=\frac1{\sqrt5}\begin{pmatrix}\varphi\\1\end{pmatrix}-\frac1{\sqrt5}\begin{pmatrix}\psi\\1\end{pmatrix}$$

Mỗi tháng, phần thứ nhất được nhân với $\varphi$, phần thứ hai được nhân với $\psi$. Sau $k-1$ tháng, số ở hàng trên của phần thứ nhất đi từ $\varphi$ đến $\varphi^k$, của phần thứ hai đi từ $\psi$ đến $\psi^k$. Đó là **công thức Binet**:

$$F_k=\frac{\varphi^k-\psi^k}{\sqrt5}$$

Bác Edmund đọc đi đọc lại. Bác bảo cả đời chưa từng có $\sqrt5$ con thỏ nào, và cũng không muốn có.

## Ai ngờ căn bậc hai lại đếm được thỏ

Bác khỏi phải lo. Hai phần kia phần nào cũng xấu xí, đầy căn bậc hai, nhưng hiệu của chúng luôn là số nguyên, vì cỗ máy bắt đầu bằng số nguyên và từ đó chỉ làm phép cộng.

| Tháng thứ $k$ | $\varphi^k/\sqrt5$ | $\psi^k/\sqrt5$ | Hiệu |
|---:|---:|---:|---:|
| 1 | 0,7236 | −0,2764 | 1 |
| 2 | 1,1708 | 0,1708 | 1 |
| 3 | 1,8944 | −0,1056 | 2 |
| 6 | 8,0249 | 0,0249 | 8 |
| 12 | 144,0014 | 0,0014 | 144 |

Hãy nhìn cột thứ ba. Vì $\psi$ nằm giữa $-1$ và $0$ nên các lũy thừa của nó teo dần về $0$. Ngay từ tháng đầu, độ lớn của phần thứ hai đã nhỏ hơn $\tfrac12$. Vậy ta có thể bỏ phần ấy đi và lấy số nguyên gần $\varphi^k/\sqrt5$ nhất. Nhờ thế mà tính được tháng thứ $100$, khỏi cần chín mươi chín tháng trước đó.

Còn đàn thỏ lớn nhanh cỡ nào? Lấy số thỏ mỗi tháng chia cho số thỏ tháng liền trước: $1$; $2$; $1{,}5$; $1{,}667$; $1{,}6$; $1{,}625$; $1{,}615$; $1{,}619$. Các thương số tiến gần đến $\varphi$, nhưng không tiến từ một phía. Chúng nhảy qua nhảy lại, lúc lớn hơn, lúc nhỏ hơn, vì $\psi$ là số âm nên lũy thừa mỗi tháng lại đổi dấu. Cứ mỗi tháng, bước nhảy chỉ còn khoảng $0{,}38$ lần bước trước, và $0{,}38$ chính là $|\psi|/\varphi$.

![Hình 4. Số thỏ tháng này chia cho số thỏ tháng trước. Các điểm nhảy qua nhảy lại hai bên φ và mỗi lúc một gần hơn.](figs/04-vi.svg)

## Khởi đầu thế nào rồi cũng quên

Ông hàng xóm của bác Edmund khởi đầu bằng một đôi, tháng sau mua thêm hai đôi. Sổ của ông ghi $1;3;4;7;11;18;29$. Danh sách thì khác, nhưng $29:18\approx1{,}611$, và sau mấy tháng nữa thương số cũng là $1{,}618$. Khởi đầu chỉ quyết định phần dọc theo $(\varphi;1)$ lớn hay nhỏ. Khởi đầu khác đi thì phần ấy vẫn lớn lên theo đúng con số đó. Thương số chỉ đi về chỗ khác nếu phần này hoàn toàn không có, như khi khởi đầu bằng $(\psi;1)$. Trại ấy cứ cách một tháng lại có số thỏ âm, và chẳng ông hàng xóm nào nuôi kiểu đó.

![Hình 5. Các mũi tên của hai trại thỏ, mỗi mũi tên chỉ vẽ điểm ở đầu mũi. Điểm của cả hai trại đều kéo về đường thẳng của (φ; 1).](figs/05-vi.svg)

## Quy luật khác, vẫn cỗ máy ấy

Những điều trên không riêng gì cho thỏ. Hệ thức nào có dạng $a_{k+2}=p\,a_{k+1}+q\,a_k$ cũng thành một ma trận có $p$ và $q$ ở hàng đầu, còn hàng thứ hai chỉ lo chép lại. Phương trình đặc trưng là $\lambda^2-p\lambda-q=0$, vì vết là $p$ và định thức là $-q$.

| Hệ thức | Dãy số | Trị riêng | Công thức |
|---|---|---|---|
| $a_{k+2}=a_{k+1}+a_k$ | 0; 1; 1; 2; 3; 5 | $\varphi$ và $\psi$ | $(\varphi^k-\psi^k)/\sqrt5$ |
| $a_{k+2}=a_{k+1}+2a_k$ | 0; 1; 1; 3; 5; 11 | 2 và −1 | $(2^k-(-1)^k)/3$ |
| $a_{k+2}=4a_{k+1}-4a_k$ | 0; 1; 4; 12; 32; 80 | 2, nghiệm kép | $k\,2^{k-1}$ |

Hàng thứ hai là của giống thỏ mỗi tháng sinh hai đôi. Phương trình $\lambda^2-\lambda-2=0$ có hai nghiệm là $2$ và $-1$. Vậy công thức phải là $c\cdot2^k+d\cdot(-1)^k$, còn $c$ và $d$ thì hỏi khởi đầu. Với $k=0$, dãy có số $0$, nên $c+d=0$. Với $k=1$, dãy có số $1$, nên $2c-d=1$. Suy ra $c=\tfrac13$ và $d=-\tfrac13$. Thử với $k=5$: $(32+1)/3=11$. Với giống thỏ này thì Oliver nói đúng về nhịp tăng, vì về lâu dài mỗi tháng đàn thỏ quả thật gấp đôi. Hàng thứ ba có trị riêng kép mà chỉ có một hướng vector riêng. Vậy là thiếu mất một phần, và thừa số $k$ xen vào, như ở mục 8.5.

Người ta dùng cách này cho bao nhiêu việc ngoài chuyện chuồng thỏ. Có mấy cách lên một cầu thang nếu mỗi bước lên một hoặc hai bậc? Trong hồ sẽ có bao nhiêu cá con, cá lứa và cá già? Có ba lứa tuổi thì dùng mũi tên có ba số. Trong mũi tên khởi đầu, chỉ cần có mặt vector riêng của trị riêng lớn nhất (tính theo môđun) thì về lâu dài, phần ấy quyết định tất cả. Môđun lớn hơn $1$ thì các con số tăng mãi, nhỏ hơn $1$ thì chúng lụi dần.

## Điều cuốn sổ không ghi

Nếu bác Edmund quay tay quay suốt hai năm, cỗ máy hứa sẽ có $46\,368$ đôi. Máy cộng không sai chỗ nào. Nhưng người ta đã dặn máy rằng không con thỏ nào chết, bắp cải lúc nào cũng đủ, và cánh đồng thì không có bờ rào. Trong vài tháng, điều đó gần đúng. Sau đó thì chính quy luật mới sai, và không trị riêng nào chữa được. Đến tháng Hai, bác Edmund đếm được $97$ đôi. Phần còn lại là chuyện của con diều hâu, con cáo và một cái lỗ dưới bờ rào.

## Con đường đã đi

![Hình 6. Con đường từ quy luật của trại thỏ đến công thức cho tháng bất kỳ.](figs/06-vi.svg)

Ở trang cuối cuốn sổ, chỗ không còn đủ để vẽ một cây bắp cải, bác Edmund viết:

::: {.verse}
**Tháng này và tháng trước**

| Tháng này để ở hàng trên,
|     Tháng qua hàng dưới, đứng liền với nhau.
| Quay đi, tổng nhảy lên đầu,
|     Số trên nhường chỗ, lùi sau nhẹ nhàng.
| Số $\varphi$ lớn, bước đàng hoàng,
|     Kéo theo cả trại, cả làng thỏ con.
| Số $\psi$ nhảy nhót lon ton,
|     Nhỏ dần, nhỏ mãi, chẳng còn ai nghe.
:::

Vậy là cỗ máy nói được sang năm sẽ ra sao, miễn là quy luật vẫn đúng. Nhưng cô bé Alice để ý một chuyện khác. Bác Edmund chưa từng nghe nói đến $\varphi$. Bác chỉ quay tay quay, hết tháng này sang tháng khác, và cuối cùng con số ấy tự hiện ra trong các thương số. Nếu chỉ cần quay là đủ, liệu ta có tìm được trị riêng lớn nhất của một cỗ máy khóa kín, mà bên trong có những số gì ta không hề biết?

## Bí mật toán học

> Hệ thức $a_{k+2}=p\,a_{k+1}+q\,a_k$ chính là
>
> $$\begin{pmatrix}a_{k+2}\\a_{k+1}\end{pmatrix}=\begin{pmatrix}p&q\\1&0\end{pmatrix}\begin{pmatrix}a_{k+1}\\a_k\end{pmatrix}$$
>
> Phương trình đặc trưng là $\lambda^2-p\lambda-q=0$.
>
> **Hai nghiệm khác nhau** $\lambda_1$, $\lambda_2$: khi ấy $a_k=c_1\lambda_1^k+c_2\lambda_2^k$. **Một nghiệm kép** $\lambda\ne0$: khi ấy $a_k=(c_1+c_2k)\lambda^k$. Các số $c_1$ và $c_2$ tìm từ hai số đầu $a_0$ và $a_1$.
>
> **Dãy Fibonacci:** $p=q=1$, $a_0=0$, $a_1=1$ cho $F_k=(\varphi^k-\psi^k)/\sqrt5$, và $F_{k+1}/F_k$ tiến đến $\varphi=(1+\sqrt5)/2$.

Ở đây $a_k$ chỉ là con số đứng ở vị trí thứ $k$ trong dãy. Công thức bảo ta: lũy thừa mỗi trị riêng lên bậc $k$, rồi trộn các kết quả theo tỷ lệ mà khởi đầu đòi hỏi.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hệ thức truy hồi | Trang sổ viết từ hai trang trước | Mô tả sự tăng trưởng từng bước một |
| Hai tháng trong một mũi tên | Tháng này chuyển xuống dưới thành tháng trước | Biến một hệ thức thành ma trận |
| $\varphi$ | Đàn thỏ tăng đều đặn | Biết nhịp tăng về lâu dài |
| $\psi$ | Bước nhảy nhỏ qua lại hai bên | Biết vì sao thương số nhảy và bao lâu thì yên |
| Công thức Binet | Hai phần đầy căn bậc hai, hiệu là số nguyên | Nhảy thẳng đến tháng thứ 100 |
| Khởi đầu khác | Trại của ông hàng xóm | Thấy rằng khởi đầu không đổi được nhịp tăng |
| Giới hạn của quy luật | 46 368 đôi thỏ và một bờ rào | Hỏi xem mô hình đã bỏ qua những gì |

## Thử nghĩ xem

1. Bạn lên năm bậc cầu thang, mỗi bước lên một hoặc hai bậc. Có bao nhiêu cách lên? Hãy tìm hệ thức trước: bước cuối cùng là một bậc hay hai bậc.
2. Tìm công thức cho dãy $0;1;5;19;65;\dots$ có hệ thức $a_{k+2}=5a_{k+1}-6a_k$.
3. Quy luật của bác Edmund thay đổi: từ nay, mỗi tháng sau khi thỏ con ra đời và trước khi đếm, một nửa số đôi bị chết, thỏ non cũng như thỏ lớn. Về lâu dài mỗi tháng đàn thỏ được nhân với số nào?

::: {.answers}
**Lời giải.** 1. Gọi $w_n$ là số cách lên $n$ bậc, ta có $w_n=w_{n-1}+w_{n-2}$, với $w_1=1$, $w_2=2$. Vậy $w_3=3$, $w_4=5$, $w_5=8$. 2. Phương trình $\lambda^2-5\lambda+6=0$ có nghiệm $2$ và $3$. Khởi đầu $0;1$ cho $a_k=3^k-2^k$. 3. Ghi $y$ đôi non và $g$ đôi trưởng thành vào một mũi tên $(y;g)$. Theo quy luật cũ, tháng sau có $g$ đôi non, vì mỗi đôi trưởng thành sinh một đôi, và có $y+g$ đôi trưởng thành. Ma trận là $\begin{pmatrix}0&1\\1&1\end{pmatrix}$, có vết $1$ và định thức $-1$, nên các trị riêng lại là $\varphi$ và $\psi$. Bây giờ ma trận được nhân với $\tfrac12$, nên các trị riêng cũng vậy. Số lớn nhất là $\varphi/2\approx0{,}81$, nhỏ hơn $1$, nên trại thỏ lụi dần.
:::

## Ghi chú lịch sử

**Già hơn đàn thỏ.** Năm 1202, Leonardo người thành Pisa, mà ta gọi là Fibonacci, hỏi trong cuốn *Liber abaci* rằng một đôi thỏ nhốt trong khu đất có tường vây kín thì sau một năm sinh ra bao nhiêu đôi. Dãy số này còn già hơn câu hỏi ấy. Khoảng năm mươi năm trước đó, Gopala và Hemachandra đã nghiên cứu dãy số ở Ấn Độ, khi bàn về nghệ thuật làm thơ tiếng Phạn. Âm tiết dài ngân hai phách, âm tiết ngắn ngân một phách, nên đếm số nhịp điệu của một câu thơ cũng giống như đếm số cách lên cầu thang. Công thức có $\sqrt5$ mang tên Jacques Binet, người đưa ra công thức ấy năm 1843. Lúc ấy đàn thỏ đã sinh sôi hơn sáu trăm năm.

*Nguồn: MacTutor, "Leonardo Pisano Fibonacci" và "Jacques Philippe Marie Binet"; K. Gopalakrishnan, "Gopala-Hemachandra codes revisited", arXiv 2004.00821.*
