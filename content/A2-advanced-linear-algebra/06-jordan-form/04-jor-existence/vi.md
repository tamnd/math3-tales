---
title: Bắt đầu từ bậc trên cùng
form: 2
quote: "Lắp xong mà còn thừa một bậc thì bậc ấy là của bạn. Xin chúc mừng. Xin đừng gửi trả."
by: "Tờ hướng dẫn Tự lắp cầu thang tại nhà, trang 11, dòng chữ nhỏ"
---

Trên nắp chiếc hộp dẹt ghi rằng không cần dụng cụ, không cần ai giúp và cũng không cần có khiếu. Trong hộp có một tấm biển, một túi đinh vít và tờ hướng dẫn bằng mười một thứ tiếng. Mười thứ tiếng đầu chỉ kể những gì nhà sản xuất không đền. Thứ tiếng thứ mười một là tiếng Latinh, nên giáo sư Abel cầm tờ giấy ra ngồi cạnh lò sưởi và dặn đừng ai quấy. Oliver chẳng đợi. Cậu bắt đầu từ chỗ người ta vẫn bắt đầu khi xây nhà: từ dưới đất.

Một giờ sau, cậu có hai bậc thấp, một túi đinh vít còn nguyên, và chưa có chiếc cầu thang nào. Trong hộp thiếu mất một bậc chăng? Hay là phải bắt đầu từ chỗ khác?

## Từ dưới đất lên

Tấm biển trong hộp là thế này:

$$N=\begin{pmatrix}0&1&0\\0&0&0\\0&1&0\end{pmatrix},\qquad N\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}y\\0\\y\end{pmatrix}$$

Máy này chỉ để ý đến mặt số ở giữa. Số $y$ trên đó được chép sang mặt thứ nhất và mặt thứ ba, còn lại bỏ hết. Sau nhịp đầu, mặt số ở giữa chỉ $0$, nên sau nhịp thứ hai mọi mặt số đều chỉ $0$. Vậy $N^2=0$, máy này lũy linh, đúng loại máy của truyện trước.

![Hình 1. Một nhịp của cỗ máy trong hộp, đọc từ trái sang phải: số y ở mặt giữa đi sang mặt thứ nhất và mặt thứ ba. Hai số x và z không đi đâu cả.](figs/01-vi.svg)

Cầu thang là gì thì ta cũng biết rồi: một chuỗi vector, mỗi vector rơi xuống vector ngay bên dưới, vector thấp nhất rơi về vector 0. Vậy để làm bậc thấp nhất, Oliver tìm thứ gì rơi về vector 0 ngay lập tức. Tha hồ mà chọn, vì mọi cú đẩy có $y=0$ đều như thế. Cậu lấy $(1;\ 0;\ 0)$, bắt vít xuống sàn, rồi đi tìm cú đẩy nào rơi trúng bậc ấy. Muốn vậy phải có $(y;\ 0;\ y)=(1;\ 0;\ 0)$, tức là $y$ vừa bằng $1$ vừa bằng $0$. Không có cú đẩy nào như thế. Cậu thử $(0;\ 0;\ 1)$, và cũng chẳng khá hơn.

![Hình 2. Công trình của Oliver sau một giờ. Trên sàn có hai bậc thấp, và chẳng có gì rơi xuống bậc nào.](figs/02-vi.svg)

"Thế thì máy này không có cầu thang," Oliver bảo, "mà trong hộp lại còn thiếu một bậc." Cậu có hai bậc, trong khi không gian có ba chiều. Nhưng hãy xem cậu được chọn trong những gì:

| Bậc thấp nhất | $y$ phải bằng | Có gì rơi xuống đó không? |
|---|---|---|
| $(1;\ 0;\ 0)$ | $1$ và $0$ | không có |
| $(0;\ 0;\ 1)$ | $0$ và $1$ | không có |
| $(2;\ 0;\ 3)$ | $2$ và $3$ | không có |
| $(1;\ 0;\ 1)$ | $1$ | có, chẳng hạn $(0;\ 1;\ 0)$ |

Cả bốn đều rơi về vector 0, và đứng dưới đất mà nhìn thì chẳng khác gì nhau. Chỉ bậc nào có số đầu bằng số cuối thì phía trên mới có thứ rơi xuống. Mặt đất không cho ta biết chỗ nào dựng được cầu thang.

## Từ trên xuống

Alice làm ngược lại. Cô bé lấy một cú đẩy *chưa* mất sau nhịp đầu, rồi để chính cỗ máy cho biết bên dưới có gì:

$$(0;\ 1;\ 0)\ \to\ (1;\ 0;\ 1)\ \to\ (0;\ 0;\ 0)$$

Thế là được một cầu thang hai bậc, mà cô chỉ phải tìm một bậc. Bậc kia do nhịp máy đặt xuống.

Không gian có ba chiều, vậy còn thiếu một bậc. Những gì rơi về vector 0 ngay nhịp đầu họp thành một mặt phẳng, gồm các cú đẩy $(x;\ 0;\ z)$. Một hướng của mặt phẳng ấy đã dùng rồi, là $(1;\ 0;\ 1)$. Mặt phẳng còn chỗ cho một hướng nữa, và cái bậc $(1;\ 0;\ 0)$ của Oliver bây giờ lại đắc dụng. Đó là một bậc rời đứng cạnh cầu thang. Ba bậc này có bậc nào thừa không? Một hỗn hợp của chúng là

$$a\,(1;\ 0;\ 1)+b\,(0;\ 1;\ 0)+c\,(1;\ 0;\ 0)=(a+c;\ b;\ a),$$

và chỉ bằng vector 0 khi $a$, $b$, $c$ đều bằng $0$. Vậy ba bậc ấy là một cơ sở. Viết tấm biển trong cơ sở này thì thấy ngay cả bộ. Mỗi cột ghi số phận của một bậc: bậc thứ nhất rơi về vector 0, bậc thứ hai rơi xuống bậc thứ nhất, bậc thứ ba rơi về vector 0.

$$\begin{pmatrix}0&1&0\\0&0&0\\0&0&0\end{pmatrix}$$

Bấy giờ Oliver cũng lắp từ trên xuống, nhưng cậu lấy một cú đẩy khác là $(2;\ 1;\ 0)$. Cú đẩy ấy rơi xuống $(1;\ 0;\ 1)$ rồi về vector 0. Bậc rời thì cậu dùng $(0;\ 0;\ 1)$ của mình. Cách này cũng được việc như cách kia, và tấm biển viết trong cơ sở *của cậu* cũng y như thế.

![Hình 3. Hai người lắp, một cỗ máy. Vector ghi trên các bậc thì khác nhau, nhưng ai cũng được một cầu thang hai bậc và một bậc rời.](figs/03-vi.svg)

::: {.verse}
**Tự lắp cầu thang**

| Đặt liều một bậc dưới nhà,
| Ngó lên chờ mãi, chẳng ra bậc nào.
| Hãy tìm cú đẩy trên cao,
| Thả rơi, mỗi nhịp đặt vào bậc sau.
| Nhìn xem còn trống nơi đâu,
| Kê thêm bậc lẻ cho mau kín sàn.
| Còn dư đinh vít một bàn,
| Ai xây cũng thế, chớ than thở gì.
:::

## Khi bộ cầu thang lớn hơn

Trong một chiếc hộp lớn có thể có nhiều cầu thang, và nếu cứ chọn bậc trên cùng tùy thích, hai bậc có khi lại rơi xuống cùng một bậc. Cần một thứ tự làm việc không thể hỏng.

Ông Edmund có sẵn một thứ tự như thế mà không biết. Mỗi lần gửi cầu thang đi, ông tháo các bậc trên cùng trước, vì chúng thò ra ngoài hộp. Rồi ông tháo lớp tiếp theo, cho đến khi đậy được nắp.

![Hình 4. Bộ 4; 2 và 1. Mỗi lần tháo các bậc trên cùng (nét đứt), phần còn lại vẫn là một bộ cầu thang nhỏ hơn. Cuối cùng chỉ còn một bậc, và lần sau tháo nốt bậc ấy.](figs/04-vi.svg)

Trên một bộ cầu thang, mỗi nhịp mọi thứ rơi xuống một bậc, và chẳng có gì rơi xuống bậc trên cùng. Vậy tất cả những gì có thể đi ra khỏi máy, tức là **ảnh** của $N$, chính là bộ ấy bỏ đi các bậc trên cùng. Trong truyện 6.3, mỗi cầu thang mất một đồng xu ở dưới cùng. Ở đây, mỗi cầu thang mất một chỗ ở trên cùng. Vẫn là nhịp ấy thôi: một đồng xu rơi ra ở dưới, các đồng khác xuống một bậc, và bậc trên cùng bỏ trống.

Bây giờ hãy đọc ngược lại. Cho $N$ là một máy lũy linh bất kỳ trên không gian $n$ chiều, và ta chưa biết trong đó có cầu thang hay không. Hãy nhìn vào ảnh của máy. Đó là một không gian nhỏ hơn. Thật vậy, nếu nhịp đầu không làm mất gì thì mọi thứ lại đi ra đủ, nhịp sau cũng không mất gì, và máy chẳng bao giờ lặng. Trong không gian nhỏ ấy máy vẫn chạy được, vì cho vào thứ gì thì cái đi ra cũng nằm trong ảnh. Vậy ta xét ảnh của ảnh, rồi ảnh của ảnh ấy, cho đến khi không gian có số chiều bằng $0$. Ở đó chẳng phải lắp gì. Từ đó ta quay về, lần lượt qua từng không gian. Mỗi lần như thế, cầu thang trong ảnh đã có sẵn, ta chỉ thêm hai thứ:

1. **Các bậc trên cùng.** Bậc cao nhất $w$ của mỗi cầu thang trong ảnh là thứ đã đi ra khỏi máy. Vậy có một vector $u$ với $Nu=w$. Đặt $u$ lên trên cùng. Lúc nãy Oliver cũng ngó lên như thế, nhưng hai bậc thấp của cậu chưa từng đi ra khỏi máy, và chẳng ai báo cho cậu biết.
2. **Các bậc rời.** Các bậc thấp nhất đều rơi về vector 0. Những vector rơi về vector 0 họp thành hạt nhân. Nếu số chiều của hạt nhân lớn hơn số cầu thang thì thêm bậc rời cho đến khi đủ số chiều.

![Hình 5. Từ ảnh lên cả không gian. Trong ảnh có hai cầu thang 2 và 1 (màu gỗ). Mỗi chiếc được thêm một bậc trên cùng (màu cam), và hai bậc rời (màu xanh) lấp phần còn lại của hạt nhân. Tất cả có 3 + 2 + 2 = 7 bậc.](figs/05-vi.svg)

Ta đi hết con đường ấy một lần, với cỗ máy biến $(a;\ b;\ c;\ d)$ thành $(b+d;\ c;\ 0;\ 0)$. Hai nhịp cho $(c;\ 0;\ 0;\ 0)$, ba nhịp thì được vector 0.

| Không gian | Gồm những gì | Thêm vào | Cầu thang |
|---|---|---|---|
| ảnh của ảnh | $(p;\ 0;\ 0;\ 0)$ | bậc rời $(1;\ 0;\ 0;\ 0)$ | 1 |
| ảnh | $(p;\ q;\ 0;\ 0)$ | bậc trên cùng $(0;\ 1;\ 0;\ 0)$ | 2 |
| cả không gian | $(a;\ b;\ c;\ d)$ | bậc trên cùng $(0;\ 0;\ 1;\ 0)$, bậc rời $(0;\ 1;\ 0;\ -1)$ | 3 và 1 |

Vậy rốt cuộc có phải là "từ trên xuống" không? Với một cầu thang thì phải: lấy một cú đẩy lâu mất, các nhịp máy sẽ đặt nốt phần còn lại. Với nhiều cầu thang, ta bắt đầu từ những gì trụ lại lâu nhất, tức là ảnh nhỏ nhất, vì phía trên các bậc ở đó chắc chắn có thứ rơi xuống. Rồi mỗi vòng lại đặt thêm một lớp bậc trên cùng.

Số bậc như thế đã đúng chưa? Gọi $r$ là số chiều của ảnh và $s$ là số cầu thang trong đó. Các bậc trên cùng thêm vào là $s$ bậc. Phần rơi về vector 0, tức hạt nhân, có $n-r$ chiều, vì với một ánh xạ tuyến tính, số chiều bị mất và số chiều còn lại cộng lại đúng bằng $n$ (quyển A1, Chương 6). Các bậc thấp nhất đã chiếm $s$ chiều, vậy phải thêm $n-r-s$ bậc rời:

$$r+s+(n-r-s)=n.$$

Với chiếc hộp của Oliver thì đó là $1+1+1=3$. Cũng không có bậc nào là hỗn hợp, tức là tổ hợp tuyến tính, của các bậc khác. Giả sử một hỗn hợp của tất cả các bậc bằng vector 0, và cho máy chạy một nhịp. Các bậc thấp nhất và các bậc rời mất hết. Mỗi bậc khác rơi xuống một bậc của ảnh. Hai bậc khác nhau không bao giờ rơi trúng cùng một chỗ, vì cầu thang nào cũng chỉ rơi dọc theo chính mình. Mà các bậc của ảnh thì độc lập với nhau. Vậy những con số đứng trước các bậc ấy phải bằng $0$. Chỉ còn lại hỗn hợp của các bậc thấp nhất và các bậc rời, nhưng ta đã chọn chúng độc lập với nhau. Vậy mọi con số đều bằng $0$.

Thế là trả lời xong câu hỏi bên quầy. Trên không gian hữu hạn chiều, máy lũy linh nào cũng tháo được thành những cầu thang, và điều này đúng trên mọi trường.

## Trả phần kéo giãn về chỗ cũ

Từ đầu đến giờ ta mới chỉ nói chuyện rơi. Nhưng cỗ máy của truyện 6.2 có hai cánh cửa, và sau cửa $2$ mọi thứ được gấp đôi. Ở đó ta đã bớt phần gấp đôi đi, và phần còn lại là lũy linh: $P-2I$ đưa $(0;\ 1;\ 0)$ xuống $(1;\ 1;\ 0)$, rồi đưa về vector 0. Một cầu thang hai bậc! Trả phần gấp đôi về chỗ cũ thì mỗi bậc vừa gấp đôi *vừa* rơi:

$$\begin{gathered}P\,(1;\ 1;\ 0)=2\,(1;\ 1;\ 0),\\P\,(0;\ 1;\ 0)=2\,(0;\ 1;\ 0)+(1;\ 1;\ 0).\end{gathered}$$

Trên tấm biển, chuyện rơi là số $1$ nằm ngay phía trên đường chéo chính, còn chuyện kéo giãn là số $2$ nằm trên đường chéo ấy. Cứ thế, một cầu thang $k$ bậc ứng với số $\lambda$ cho một tấm biển vuông gọi là **khối Jordan** $J_k(\lambda)$. Đây là khối ba bậc, và khối hai bậc của ta:

$$J_3(\lambda)=\begin{pmatrix}\lambda&1&0\\0&\lambda&1\\0&0&\lambda\end{pmatrix},\qquad J_2(2)=\begin{pmatrix}2&1\\0&2\end{pmatrix}$$

Theo truyện 6.2, nếu đa thức đặc trưng tách được thành các nhân tử $t-\lambda$ trên trường đang xét thì các không gian riêng suy rộng lấp đầy cả không gian. Bây giờ ta biết thêm rằng trong mỗi căn phòng ấy đều có những cầu thang. Vậy có một cơ sở mà trong đó tấm biển chỉ gồm các khối Jordan xếp dọc đường chéo chính, còn lại toàn số $0$. Đó là **dạng chuẩn Jordan** của cỗ máy. Trên các số phức, đa thức nào cũng tách được, nên ở đó mọi tấm biển vuông đều có dạng chuẩn Jordan. Trên các số thực, phép quay một phần tư vòng không có, vì không có trị riêng thực. Máy vẫn là máy cũ, ta chỉ chọn những vector tiện hơn để mô tả.

Nhiều khi đọc ra được dạng chuẩn mà chưa cần lắp gì. Một khách hàng đánh mất tấm biển và chỉ còn nhớ hai điều: đa thức đặc trưng $\chi=(t-1)^3(t+2)^2$ và đa thức tối tiểu $m=(t-1)^2(t+2)$. Hai đa thức này cho biết gì, truyện 6.2 đã kể. Số mũ trong $\chi$ là số chiều của căn phòng, tức là tổng số bậc thang. Số mũ trong $m$ là số lần cân để căn phòng trống hẳn, tức là độ dài của cầu thang dài nhất.

| Số | Tổng số bậc thang | Cầu thang dài nhất | Bộ |
|---|---|---|---|
| $1$ | 3 | 2 | 2 và 1 |
| $-2$ | 2 | 1 | 1 và 1 |

![Hình 6. Cỗ máy của người khách ở dạng chuẩn Jordan. Mỗi hình vuông có màu là một cầu thang: một chiếc hai bậc và một chiếc một bậc ứng với số 1, hai bậc rời ứng với số −2.](figs/06-vi.svg)

Ở đây còn đọc được cả số cầu thang ứng với $\lambda$. Mỗi cầu thang có đúng một bậc thấp nhất, và các bậc thấp nhất sinh ra không gian riêng $E_\lambda$. Vậy có $\dim E_\lambda$ cầu thang, trong ví dụ này là hai chiếc cho mỗi số. Nhưng không phải lúc nào chỉ hai đa thức ấy cũng đủ để quyết định. Nếu có tất cả bốn bậc và cầu thang dài nhất có hai bậc thì có thể là 2 và 2, cũng có thể là 2; 1 và 1.

Lúc lên đèn, giáo sư Abel từ chỗ lò sưởi quay lại. Ông đã dịch xong phần tiếng Latinh. Không kể dòng chữ nhỏ thì phần ấy chỉ có một câu, dặn rằng phải bắt đầu từ bậc trên cùng.

## Con đường đã đi

![Hình 7. Con đường đã đi.](figs/07-vi.svg)

Alice và Oliver chọn những vector khác nhau, vậy mà cả hai đều được một cầu thang hai bậc và một bậc rời. Đó có phải là may không? Ông Edmund bảo không. Theo ông, bộ cầu thang đã định sẵn từ khi chưa ai mở hộp, và ông gọi được tên của bộ ấy khi trùm khăn kín mắt. Làm sao biết được cầu thang của một cỗ máy mà mình không nhìn thấy?

## Bí mật toán học

> **Bao giờ cũng có cầu thang.** Cho $N$ lũy linh trên không gian hữu hạn chiều $V$. Khi đó $V$ có một cơ sở gồm toàn các chuỗi của $N$.
>
> **Khối Jordan.** $J_k(\lambda)$ là ma trận cỡ $k\times k$ có $\lambda$ ở mọi vị trí trên đường chéo chính, số $1$ ở các vị trí ngay phía trên đường chéo ấy, và $0$ ở mọi chỗ khác.
>
> **Dạng chuẩn Jordan.** Cho $V\neq\{0\}$ hữu hạn chiều, và $\chi_T$ tách được thành các nhân tử $t-\lambda$ trên trường $F$. Khi đó $V$ có một cơ sở mà trong đó ma trận của $T$ gồm các khối Jordan xếp dọc đường chéo chính. Trên các số phức, điều này đúng với mọi $T$.
>
> **Cách đọc.** Với mỗi trị riêng $\lambda$: tổng cỡ của các khối bằng bội của $\lambda$ trong $\chi_T$, số khối là $\dim E_\lambda$, và cỡ của khối lớn nhất là số mũ của $t-\lambda$ trong $m_T$.

$T$ là cỗ máy, $\chi_T$ là đa thức đặc trưng và $m_T$ là đa thức tối tiểu của máy, còn $E_\lambda$ gồm các vector $v$ có $Tv=\lambda v$. Ở đây mỗi chuỗi được viết từ bậc thấp nhất lên bậc trên cùng, nên các số 1 nằm *phía trên* đường chéo chính. Có sách viết theo chiều ngược lại, và các số 1 nằm phía dưới.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Bắt đầu từ bậc trên cùng | Nhịp máy tự đặt các bậc bên dưới | Tìm được một chuỗi mà không phải đoán |
| Ảnh của $N$ | Bộ cầu thang đã tháo các bậc trên cùng | Làm bài toán nhỏ dần cho đến hết |
| Khối Jordan $J_k(\lambda)$ | Cầu thang mà mỗi bậc còn được kéo giãn | Mọi việc của máy trong một căn phòng đều ghép từ những khối này |
| Dạng chuẩn Jordan | Các cầu thang đứng cạnh nhau dọc đường chéo chính | Đọc được ngay các bậc thang, kể cả khi máy không chéo hóa được |

## Thử nghĩ xem

1. Một máy biến $(x;\ y;\ z)$ thành $(x-y;\ x-y;\ 0)$. Hãy lắp các cầu thang của máy.
2. Một máy biến $(a;\ b;\ c;\ d)$ thành $(b;\ 0;\ d;\ 0)$. Có người chọn hai bậc trên cùng là $(0;\ 1;\ 0;\ 0)$ và $(1;\ 1;\ 0;\ 0)$. Hỏng ở chỗ nào, và nên chọn bậc trên cùng thứ hai ra sao?
3. Một tấm biển cỡ 3 có đa thức đặc trưng $(t-5)^3$, và không gian riêng ứng với $5$ là một mặt phẳng. Dạng chuẩn Jordan là gì?

::: {.answers}
**Lời giải.**

1. $(1;\ 0;\ 0)$ rơi xuống $(1;\ 1;\ 0)$, rồi về vector 0. Vector $(0;\ 0;\ 1)$ rơi về vector 0 ngay, và không phải là bội của $(1;\ 1;\ 0)$. Vậy có một cầu thang hai bậc và một bậc rời.
2. Cả hai rơi xuống cùng một bậc $(1;\ 0;\ 0;\ 0)$. Vậy chỉ có ba vector khác nhau, mà $(1;\ 1;\ 0;\ 0)$ lại là tổng của hai vector kia. Hãy lấy $(0;\ 0;\ 0;\ 1)$ làm bậc trên cùng thứ hai. Bậc ấy rơi xuống $(0;\ 0;\ 1;\ 0)$, và ta có hai cầu thang hai bậc.
3. Mặt phẳng có hai chiều, nên có hai cầu thang, tất cả có ba bậc. Đó là bộ 2 và 1. Dạng chuẩn gồm hai khối $J_2(5)$ và $J_1(5)$.
:::

## Ghi chú lịch sử

**Không phải trên các số phức.** Năm 1870, Camille Jordan xuất bản cuốn "Traité des substitutions et des équations algébriques", cuốn sách đầu tiên viết về nhóm. Trang 114 mở đầu mục "Réduction d'une substitution linéaire à sa forme canonique", và ở đó có dạng chuẩn ngày nay mang tên ông. Trong sách, Jordan không tính với số phức mà với một trường hữu hạn, chỉ có hữu hạn con số. Karl Weierstrass đã tìm ra một định lý tương đương từ năm 1868, viết bằng một ngôn ngữ toán học khác, và có vẻ Jordan không biết điều đó. Suốt năm 1874, Jordan và Leopold Kronecker tranh cãi về hai định lý ấy. Trong tiếng Anh, cái tên "Jordan's canonical form" được thấy từ năm 1889.

*Nguồn: "Marie Ennemond Camille Jordan", MacTutor, Đại học St Andrews; Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (J)"; F. Brechenmacher, "Algebraic generality vs arithmetic generality in the controversy between C. Jordan and L. Kronecker (1874)", arXiv 0712.2566.*
