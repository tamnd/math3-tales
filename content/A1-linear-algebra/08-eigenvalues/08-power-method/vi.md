---
title: Cái thùng phải ăn lại phiếu của chính mình
form: 2
quote: "Tôi vừa trả lời xong, họ nhét luôn câu trả lời vào lại rồi hỏi tôi nghĩ sao."
by: "Cái thùng niêm phong, đơn khiếu nại gửi nhà ga"
---

Cái thùng gỗ đóng đinh bảy chỗ, quấn dây thép, lại còn niêm phong bằng sáp đỏ, và người niêm phong rõ ràng rất coi trọng việc của mình. Bên trái thùng có một khe ghi chữ VÀO, bên phải có một khe ghi chữ RA. Nhét vào một tờ phiếu viết hai con số thì bên trong có cái gì đó ụt ịt lăn một vòng, rồi một tờ phiếu khác thò ra, cũng viết hai con số.

Trên nắp thùng dán một tờ thông báo. Cấm mở thùng. Cấm lắc thùng. Và trước khi thùng lên tàu, phải sơn lên nắp trị riêng lớn nhất của cỗ máy bên trong. Có dòng chữ nhỏ ghi thêm: lớn nhất là tính theo giá trị tuyệt đối, nên $-5$ thắng $3$. Tàu chạy lúc sáu giờ sáu phút.

Oliver nhét vào tờ phiếu $(1;0)$ và nhận được $(2;1)$. Cả xưởng không còn tờ phiếu nào chưa viết. Thế là cậu cầm luôn tờ vừa thò ra, nhét trở vào.

Làm sao tìm được trị riêng lớn nhất, khi không ai được nhìn thấy cỗ máy?

![Hình 1. Cái thùng niêm phong. Phiếu vào bên trái và ra bên phải.](figs/01-vi.svg)

## Cái gì ra thì cho vào lại

Vector riêng, như ta đã biết, là mũi tên mà cỗ máy chỉ làm cho dài ra hay ngắn lại, và trị riêng $\lambda$ là con số nhân vào độ dài ấy: $A\mathbf v=\lambda\mathbf v$. Lần này không ai biết các con số của cỗ máy $A$. Ta chỉ có tiếng ụt ịt và mấy tờ giấy.

Oliver cứ thế nhét tiếp. Ở cột thứ ba, cô bé Alice lấy số thứ hai chia cho số thứ nhất rồi ghi kết quả.

| Lượt | Phiếu thò ra | Số thứ hai chia số thứ nhất | Số thứ nhất gấp mấy lần lúc trước |
|---:|---:|---:|---:|
| đầu tiên | (1; 0) | 0 | |
| 1 | (2; 1) | 0,5 | 2 |
| 2 | (5; 4) | 0,8 | 2,5 |
| 3 | (14; 13) | 0,929 | 2,8 |
| 4 | (41; 40) | 0,976 | 2,929 |
| 5 | (122; 121) | 0,992 | 2,976 |

Các con số trên phiếu lớn rất nhanh. Nhưng hãy nhìn hai cột còn lại. Hai số trên cùng một phiếu gần bằng nhau, nghĩa là mũi tên ngả dần về phương của $(1;1)$. Và phiếu sau gấp gần ba lần phiếu trước.

![Hình 2. Năm phiếu đầu tiên vẽ thành mũi tên, tất cả đều vẽ dài bằng nhau. Chúng ngả về đường nét đứt của (1; 1), và bước sau nhỏ hơn bước trước.](figs/02-vi.svg)

Cách làm này gọi là **phương pháp lũy thừa**, vì sau $k$ lượt, tờ phiếu là $A^k\mathbf x_0$, tức lũy thừa bậc $k$ của cỗ máy tác động lên tờ phiếu đầu tiên $\mathbf x_0$. Mũi tên ngả về **vector riêng mạnh nhất** (còn gọi là vector riêng trội), tức là vector riêng ứng với trị riêng có giá trị tuyệt đối lớn nhất, dù mang dấu nào. Còn mức tăng từ phiếu này sang phiếu kia thì tiến gần đến trị riêng ấy. Vậy trị riêng có vẻ là $3$. Nhưng vì sao mũi tên lại phải đi về đó?

::: {.verse}
**Cái thùng than thở**

| Người ta đút phiếu vào trong,
|     Tôi nhai cho kỹ, trả xong một lời.
| Tưởng đâu đã được nghỉ ngơi,
|     Ai ngờ tờ ấy lại mời tôi ăn.
| Nhai thêm một lượt nhọc nhằn,
|     Phiếu ra đã lớn, lại lăn trở về.
| Đời làm bếp thật ê chề:
|     Món mình vừa nấu, họ kề tận môi.
:::

## Cuộc đua của hai phần

Tờ thông báo cấm Oliver chứ không cấm chúng ta, nên ta hãy ngó vào thùng một lần. Cỗ máy có hai hàng $(2;1)$ và $(1;2)$. Cỗ máy ấy kéo giãn $(1;1)$ gấp ba và để yên $(1;-1)$. Tờ phiếu nào cũng tách được thành một phần dọc theo $(1;1)$ và một phần dọc theo $(1;-1)$. Tờ phiếu đầu tiên của Oliver lấy mỗi thứ một nửa:

$$\begin{pmatrix}1\\0\end{pmatrix}=\tfrac12\begin{pmatrix}1\\1\end{pmatrix}+\tfrac12\begin{pmatrix}1\\-1\end{pmatrix}$$

Cỗ máy không trộn hai phần với nhau. Mỗi lượt, phần thứ nhất được nhân với $3$, phần thứ hai được nhân với $1$. Sau $k$ lượt, tờ phiếu là

$$\tfrac12\cdot3^k\begin{pmatrix}1\\1\end{pmatrix}+\tfrac12\cdot1^k\begin{pmatrix}1\\-1\end{pmatrix}$$

Oliver tưởng phần thứ hai bị ăn mất rồi. Thật ra phần ấy vẫn lớn đúng như trên tờ phiếu đầu tiên, chính vì thế mà hai số trên phiếu nào cũng hơn kém nhau đúng $1$. Nhưng hãy lấy phần thứ hai chia cho phần thứ nhất. Lúc đầu ta được $1$, rồi $\tfrac13$, rồi $\tfrac19$. Ta gọi thương này là **tỷ lệ** của phần thứ hai. Tỷ lệ càng nhỏ thì phần thứ hai càng khó kéo mũi tên lệch khỏi $(1;1)$. Vậy là mũi tên đến gần đường thẳng của $(1;1)$ bao nhiêu cũng được, mà không bao giờ nằm hẳn trên đó.

![Hình 3. Hai phần sau mỗi lượt. Phần màu xanh gấp ba. Phần màu cam giữ nguyên, nên tỷ lệ của phần ấy nhỏ dần.](figs/03-vi.svg)

Cỗ máy nào nhận nhiều số hơn thì có nhiều phần hơn, mỗi vector riêng một phần, miễn là máy có đủ vector riêng (xem mục 8.4). Phần có trị riêng với giá trị tuyệt đối lớn nhất sẽ bỏ xa các phần khác.

## Cắt phiếu cho vừa khe

Đến lượt thứ 40, mỗi số trên phiếu sẽ có mười chín chữ số, mà khe thì chỉ rộng bằng ngón tay cái. Máy tính cũng gặp chuyện như vậy, vì nó ghi mỗi số vào một ô có cỡ định sẵn. Nhưng ta chỉ cần phương của mũi tên, và phương không đổi khi chia cả hai số cho cùng một số. Vì thế, sau mỗi lượt Alice chia tờ phiếu cho số lớn hơn trong hai số. Thay cho $(5;4)$, cô viết $(1;\ 0{,}8)$ vào mặt sau rồi nhét vào, và thay cho $(14;13)$ là $(1;\ 0{,}929)$. Việc này gọi là **chuẩn hóa**. Cuộc đua vẫn thế, chỉ là chạy tại chỗ.

## Một con số công bằng

Giờ đến chuyện sơn. Nhét $(2;1)$ vào thì $(5;4)$ thò ra. Số thứ nhất gấp $2{,}5$ lần, số thứ hai gấp $4$ lần. Nếu là vector riêng thật thì hai tỷ số ấy phải bằng nhau. Mũi tên này chưa phải là vector riêng, nên hai con số cãi nhau xem $\lambda$ là bao nhiêu.

Ta cần một số $r$ chung cho cả hai. Vậy hãy hỏi: bội $r\,(2;1)$ nào gần $(5;4)$ nhất? Từ đầu mũi tên $(5;4)$, ta hạ đường vuông góc xuống đường thẳng của $(2;1)$. Ở chân đường vuông góc, phần còn dư là $(5-2r;\ 4-r)$, và phần dư ấy vuông góc với $(2;1)$. Vậy tích vô hướng của chúng, tức là tổng các tích của những số cùng vị trí, bằng $0$ (xem mục 1.4):

$$2\,(5-2r)+1\,(4-r)=0,\qquad\text{nên}\quad r=\frac{2\cdot5+1\cdot4}{2\cdot2+1\cdot1}=\frac{14}{5}=2{,}8$$

Hãy nhìn phân số ấy. Ở trên là phiếu đi vào nhân với phiếu đi ra. Ở dưới là phiếu đi vào nhân với chính mình. Với tờ phiếu $\mathbf x$ nào ta cũng tính được như thế, và con số tìm được có tên là **thương Rayleigh**:

$$R(\mathbf x)=\frac{\mathbf x\cdot A\mathbf x}{\mathbf x\cdot\mathbf x}$$

Còn khi $\mathbf x$ là vector riêng thì đầu mũi tên $A\mathbf x$ đã nằm sẵn trên đường thẳng ấy, không dư chút nào, và thương đúng bằng $\lambda$.

![Hình 4. Phiếu x = (2; 1) và kết quả Ax = (5; 4). Bội gần nhất là 2,8 lần x, ở chân đường vuông góc.](figs/04-vi.svg)

| Phiếu đi vào | (1; 0) | (2; 1) | (5; 4) | (14; 13) | (41; 40) | (122; 121) |
|---|---:|---:|---:|---:|---:|---:|
| Thương Rayleigh | 2 | 2,8 | 2,975610 | 2,997260 | 2,999695 | 2,999966 |

Sau năm lượt, thương Rayleigh gần như bằng $3$, chỉ sai từ chữ số thập phân thứ năm.

## Phải quay bao lâu?

Điều đó tùy vào tỷ lệ của phần sai. Giả sử lúc đầu tỷ lệ ấy là $1$, tức là hai phần dài bằng nhau. Trong cái thùng này, mỗi lượt tỷ lệ được nhân với $\tfrac13$. Nói chung, tỷ lệ được nhân với $|\lambda_2/\lambda_1|$, trong đó $\lambda_1$ là trị riêng có giá trị tuyệt đối lớn nhất, còn $\lambda_2$ đứng thứ nhì.

| Hai trị riêng lớn nhất | Thương | Phần sai còn lại sau 5 lượt | Số lượt để còn dưới 1 % |
|---|---:|---:|---:|
| 3 và 1 | 0,333 | 0,4 % | 5 |
| 5 và 4 | 0,8 | 32,8 % | 21 |
| 1,01 và 0,99 | 0,980 | 90,5 % | 231 |

![Hình 5. Tỷ lệ phần sai sau mỗi lượt, với ba cỗ máy trong bảng.](figs/05-vi.svg)

Ở cỗ máy cuối cùng, mũi tên xoay chậm đến nỗi trông như đứng yên. Ai sốt ruột sẽ dừng lại quá sớm.

## Mũi tên đứng yên

Sáu giờ kém mười lăm, Oliver muốn làm lại từ đầu với một tờ phiếu do chính cậu chọn. Cậu lật một tờ đã dùng, viết $(1;-1)$ vào mặt sau rồi nhét vào. Thò ra $(1;-1)$. Cậu nhét lại lần nữa, tờ phiếu lại trở ra y như cũ.

"Đứng yên ngay rồi!" cậu reo lên. "Số cần tìm là một!" Rồi cậu nắn nót sơn số $1$ lên nắp thùng.

Mũi tên đứng yên là thật, nên đó đúng là vector riêng, và $1$ đúng là trị riêng. Nhưng đó không phải trị riêng lớn nhất. Tờ phiếu của cậu không có chút phần nào dọc theo $(1;1)$, mà $3\cdot0$ thì vẫn là $0$. Người chạy nhanh nhất cũng không thắng được cuộc đua mà mình không có mặt. Vậy đứng yên chỉ chứng tỏ được rằng mũi tên là một vector riêng.

Cách chữa rất đơn giản. Hãy gieo xúc xắc để chọn các số ban đầu, và làm hai lần. Chỉ cần một mẩu nhỏ của phần mạnh là đủ, vì mỗi lượt mẩu ấy lại gấp ba.

Còn hai cái thùng nữa cũng làm hỏng trò chơi. Ở cả hai thùng, không phần nào vượt lên dẫn đầu.

![Hình 6. Ba kiểu thất bại. Bên trái, phiếu đầu tiên không có phần mạnh. Ở giữa và bên phải, hai trị riêng lớn bằng nhau.](figs/06-vi.svg)

Thùng ở giữa đổi chỗ hai số trên phiếu. Các trị riêng của nó là $1$ và $-1$, có giá trị tuyệt đối bằng nhau, nên mũi tên nhảy qua nhảy lại mãi. Thùng bên phải quay một phần tư vòng. Các trị riêng $i$ và $-i$ (xem mục 8.6) đều có môđun $1$, và mũi tên cứ đi vòng tròn mãi. Còn nếu chỉ có trị riêng âm thì không sao. Với $-3$ và $1$, mỗi lượt mũi tên quay ngược đầu lại, nhưng đường thẳng của nó vẫn dừng.

## Tìm những trị riêng khác

Vậy trị riêng nhỏ hơn thì đành chịu mất sao? Không. Hãy lấy tờ phiếu đi ra trừ đi ba lần tờ phiếu đi vào. Đó là cỗ máy $A-3I$, và ta dùng được cỗ máy ấy mà không phải bóc niêm phong. Vector riêng nào cũng giữ đường thẳng của mình, chỉ có trị riêng bớt đi $3$: $3-3=0$ và $1-3=-2$. Người thắng cũ bị loại. Người thắng mới ứng với $-2$, và $-2+3=1$.

Khi được phép mở máy, ta còn cách nhanh hơn. Chọn một số $\sigma$ (đọc là "xích-ma") gần trị riêng cần tìm, rồi dùng nghịch đảo của $A-\sigma I$, tức là cỗ máy làm ngược lại (xem mục 3.3). Trước kia ta nhân với $\lambda-\sigma$, nay ta chia cho $\lambda-\sigma$, vậy các trị riêng là $1/(\lambda-\sigma)$. Với $\sigma=0{,}9$, trị riêng $1$ của ta thành $1/0{,}1=10$, còn trị riêng $3$ thành $1/2{,}1\approx0{,}476$. Bây giờ người thua cũ lại dẫn đầu rất xa. Ta làm thử hai lượt với $(1;0)$, lượt nào cũng chuẩn hóa:

$$(A-0{,}9\,I)^{-1}\approx\begin{pmatrix}5{,}238&-4{,}762\\-4{,}762&5{,}238\end{pmatrix},\qquad\begin{pmatrix}1\\0\end{pmatrix}\to\begin{pmatrix}1\\-0{,}909\end{pmatrix}\to\begin{pmatrix}1\\-0{,}995\end{pmatrix}$$

Chỉ sau hai lượt đã gần đúng là $(1;-1)$. Cách này gọi là **lặp nghịch đảo**.

## Ai cần đến cái thùng niêm phong?

"Chỉ cần hai tờ phiếu là biết hết cỗ máy," giáo sư nhận xét. "Nhét $(1;0)$ và $(0;1)$ vào thì có ngay hai cột của ma trận."

Ông nói đúng. Một cái thùng mà mỗi phiếu chỉ có hai số thì chẳng có bí mật gì đáng mất công đến thế. Nhưng có những cỗ máy mà mỗi phiếu ghi một triệu số. Bảng đầy đủ sẽ có một triệu nhân một triệu ô, không ai viết nổi đa thức đặc trưng của nó, nói gì đến giải. Thường thì hầu hết các ô đều là số $0$. Nếu mỗi hàng chỉ có mười ô khác $0$, một lượt chỉ tốn mười triệu phép nhân, và máy tính làm xong trong một cái chớp mắt. Những cỗ máy như thế không ai tháo ra cả. Người ta chỉ nhét phiếu vào. Mạng web là một cỗ máy như vậy. Mỗi trang có một số trên phiếu, cho biết trang ấy quan trọng đến đâu, và một trang là quan trọng khi có những trang quan trọng trỏ đến. Vậy cỗ máy tính số của mỗi trang từ số của các trang khác, còn ta tìm tờ phiếu đi ra vẫn giữ đúng tỷ lệ giữa các số như lúc đi vào. Đó là một vector riêng, và ta sẽ gặp lại ở Chương 9.

## Con đường đã đi

![Hình 7. Đường đến trị riêng mạnh nhất của một cỗ máy chưa ai mở. Ô cuối cùng là bước kiểm tra.](figs/07-vi.svg)

Oliver cạo số $1$ đi và sơn số $3$. Sơn còn thừa một ít, nên cậu viết thêm mấy dòng nhỏ cho người nào sau này gặp phải cỗ máy khóa kín:

::: {.verse}
**Cách dùng máy khóa**

| Nhét vào một phiếu tùy ta,
|     Tờ nào vừa mới thò ra, nhét liền.
| Đua nhau, phần mạnh vượt lên,
|     Bao nhiêu phần khác đứng bên lề đường.
| Phiếu dài, cắt ngắn là thường,
|     Chỉ cần giữ lấy cái phương ấy thôi.
| Phiếu ra chia phiếu vào rồi,
|     Được con số ấy, xin mời cứ sơn.
| Nếu ngay lượt một dừng chân,
|     Thiếu đi phần mạnh, trăm lần cũng thua.
| Lấy tờ phiếu khác mà đua,
|     Số như lần trước mới vừa lòng ta.
:::

Cái thùng kịp chuyến tàu. Về cỗ máy bên trong, người ta chỉ biết một con số và một phương, còn sáp niêm phong thì chưa ai đụng đến. Alice cất những tờ phiếu đã dùng vào túi. Nhưng nếu trong nhà không có cỗ máy nào thì sao? Với một chiếc tất, một cây bút và ba chậu đậu, bạn tìm được mấy vector riêng ngay tại nhà?

## Bí mật toán học

> Cho ma trận $A$ cỡ $n\times n$ có $n$ vector riêng độc lập tuyến tính $\mathbf v_1,\dots,\mathbf v_n$ với các trị riêng $\lambda_1,\dots,\lambda_n$, trong đó một trị riêng có giá trị tuyệt đối lớn hơn hẳn: $|\lambda_1|>|\lambda_2|\ge\dots\ge|\lambda_n|$. Cho $\mathbf x_0=c_1\mathbf v_1+\dots+c_n\mathbf v_n$ với $c_1\ne0$.
>
> **Phương pháp lũy thừa:** phương của $A^k\mathbf x_0$ tiến về đường thẳng của $\mathbf v_1$, vì
>
> $$A^k\mathbf x_0=\lambda_1^k\Bigl(c_1\mathbf v_1+c_2\Bigl(\frac{\lambda_2}{\lambda_1}\Bigr)^k\mathbf v_2+\dots+c_n\Bigl(\frac{\lambda_n}{\lambda_1}\Bigr)^k\mathbf v_n\Bigr)$$
>
> **Trị riêng:** thương Rayleigh $R(\mathbf x)=\dfrac{\mathbf x\cdot A\mathbf x}{\mathbf x\cdot\mathbf x}$ của các mũi tên ấy tiến đến $\lambda_1$.
>
> **Tốc độ:** mỗi lượt, sai số của phương được nhân với khoảng $|\lambda_2/\lambda_1|$.

Trong dấu ngoặc dài, thương nào cũng có giá trị tuyệt đối nhỏ hơn $1$, nên các lũy thừa của chúng tắt dần và chỉ còn lại $c_1\mathbf v_1$. Thừa số $\lambda_1^k$ đứng trước làm thay đổi độ dài, có khi cả chiều của mũi tên, nhưng không thay đổi đường thẳng của nó. Nếu có trị riêng là số phức, hãy đọc $|\lambda|$ là môđun.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phương pháp lũy thừa | Tờ phiếu được nhét trở vào | Tìm vector riêng mạnh nhất mà không cần ma trận |
| Vì sao đúng | Hai người chạy đua, một người mỗi lượt gấp ba | Thấy rằng các phần khác chỉ giảm tỷ lệ |
| Chuẩn hóa | Tờ phiếu cắt vừa khe | Giữ các con số ở cỡ dùng được |
| Thương Rayleigh | Chân đường vuông góc | Đọc trị riêng từ một mũi tên gần đúng |
| Tốc độ $\lvert\lambda_2/\lambda_1\rvert$ | Người thứ nhì chạy sau bao xa | Biết cần bao nhiêu lượt |
| Làm lại với phiếu khác | Người chạy không có mặt trong cuộc đua | Không vội tin mũi tên đứng yên ngay lập tức |
| Cỗ máy đã dịch đi | Người thắng cũ bị loại | Tìm các trị riêng khác |

## Thử nghĩ xem

1. Cỗ máy có hai hàng $(4;1)$ và $(2;3)$ nhận tờ phiếu $(1;0)$. Hãy làm ba lượt. Mũi tên có vẻ tiến về đường thẳng nào? Hãy thử lại bằng thêm một phép nhân.
2. Một cỗ máy gấp đôi số thứ nhất và giữ nguyên số thứ hai. Sau bao nhiêu lượt thì phần thứ hai của tờ phiếu $(1;1)$ nhỏ hơn một phần trăm phần thứ nhất? Còn tờ phiếu $(0;1)$ thì sao?
3. Oliver thấy mũi tên của mình không đổi suốt mười lượt, ít nhất là ở ba chữ số thập phân đầu. Hãy nêu hai lý do khiến cậu có thể vẫn chưa tìm được trị riêng lớn nhất.

::: {.answers}
**Lời giải.** 1. Các phiếu là $(4;2)$, $(18;14)$ và $(86;78)$. Chúng tiến về đường thẳng của $(1;1)$, và cỗ máy biến $(1;1)$ thành $(5;5)$, nên trị riêng là $5$. 2. Sau $7$ lượt, vì $2^6=64$ và $2^7=128$. Tờ phiếu $(0;1)$ lúc nào cũng trở ra y nguyên, vì nó không có phần nào dọc theo $(1;0)$. 3. Có thể mũi tên xoay chậm đến mức ba chữ số thập phân không cho thấy, như với $1{,}01$ và $0{,}99$. Hoặc tờ phiếu đầu tiên không có phần nào dọc theo vector riêng mạnh nhất. Cậu nên in thêm chữ số thập phân và thử một tờ phiếu đầu tiên khác.
:::

## Ghi chú lịch sử

**Người thợ làm dụng cụ chỉ cộng và chia đôi.** Ngày 22 tháng 7 năm 1592, tại Praha, ông Jost Bürgi, một thợ làm dụng cụ người Thụy Sĩ, dâng lên hoàng đế Rudolf II một cuốn sách chép tay. Sách chỉ cách lập bảng sin mà không cần đến hình học. Sin cho biết một điểm trên đường tròn lên cao bao nhiêu khi ta đi lên một góc cho trước, và các nhà thiên văn ngày nào cũng cần những số ấy. Hãy viết ra một cột số, gần như số nào cũng được, rồi cộng và chia đôi theo một quy tắc cố định, được kết quả lại làm y như thế, hết lần này đến lần khác. Chẳng mấy chốc các số trong cột tỷ lệ với sin của các góc cách đều nhau. Mấy ngày sau, hoàng đế thưởng cho ông 3000 đồng taler. Bürgi không nói vì sao cách ấy đúng. Các tác giả của bài báo ghi dưới đây đưa ra một chứng minh hiện đại: quy tắc của ông là một ma trận, và các giá trị sin là vector riêng ứng với trị riêng lớn nhất của nó.

*Nguồn: Menso Folkerts, Dieter Launert và Andreas Thom, "Jost Bürgi's Method for Calculating Sines", arXiv 1510.03180.*
