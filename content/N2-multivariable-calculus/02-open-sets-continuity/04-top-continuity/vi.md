---
title: Con dê đi lối khác
form: 2
quote: "Lối thẳng là để cho người cần đến nơi. Tôi đi là để được ở đâu đó."
by: "Con dê, giá như có ai hỏi nó"
---

Bác chăn cừu thích ăn xúp ngoài trời, mà muốn thế thì phải tìm được một chỗ đất bằng. Bác nghĩ đến cây cọc trong vườn sau nhà. Ngay ở chân cọc, mặt đất có độ cao $0$, và bác muốn kê một cái bàn nhỏ quanh cây cọc ấy.

Bàn có bốn chân, và xúp chỉ chịu nằm yên trong bát nếu mặt đất dưới bốn chân bàn cao gần như nhau. "Lệch chưa đến một phần mười bước, lên hay xuống, thì bác bỏ qua," bác nói. Bàn to hay nhỏ thì tùy Oliver. Nhỏ đến mấy cũng được, miễn là đủ chỗ cho một bát xúp.

Đây lại là trò chơi của truyện 2.2. Ở đó bác đố một vòng tròn, và câu đáp là số thứ tự của một tiếng chuông. Giờ bác đưa ra một mức chênh lệch về độ cao, và câu đáp là một vòng tròn quanh cây cọc. Ở mọi chỗ trong vòng, độ cao của mặt đất phải lệch khỏi $0$ ít hơn mức bác đưa ra. Riêng chỗ của cây cọc thì không tính, vì giới hạn chỉ nói về mặt đất ở xung quanh, còn ngay tại đó thế nào cũng được. Nếu Oliver đáp được mọi mức, kể cả những mức nhỏ hơn một phần mười bước, thì ta nói độ cao có **giới hạn** bằng $0$ tại cây cọc.

Một quy tắc cho mỗi chỗ một con số gọi là một **hàm số** hai biến. Độ cao của mặt đất là một quy tắc như thế. Ta viết $f(x,y)$ cho độ cao ở chỗ cách cọc vườn $x$ bước về phía đông và $y$ bước về phía bắc. Để nói độ cao có giới hạn bằng $L$ tại điểm $(0;\ 0)$, ta viết

$$f(x,y)\to L\quad\text{khi}\quad(x,y)\to(0,0)$$

![Hình 1. Mức bác đưa ra là một dải độ cao, câu đáp là một vòng tròn trên bản đồ.](figs/01-vi.svg)

## Hai mươi lối thẳng

Sau nhà có một bờ đất cũ do ông của bác chăn cừu đắp, và bên cạnh là cái rãnh nơi ông lấy đất. Ông làm cả hai theo một quy tắc. Quy tắc ấy đóng khung treo trong bếp, đã nhiều năm không ai buồn nhìn:

$$f(x,y)=\frac{xy^2}{x^2+y^4}$$

Trong sương chẳng thấy bờ đất, cũng chẳng thấy rãnh. Oliver bèn cầm một cây gậy đo, đi đến cây cọc từ hai mươi phía, lần nào cũng đi thẳng. Từ phía đông, tức là $y=0$, độ cao luôn bằng $0$. Từ phía bắc, tức là $x=0$, cũng vậy. Trên mỗi lối còn lại, cậu gặp một gờ đất thấp hoặc một rãnh nông đúng một lần, sau đó độ cao tiến đến $0$. Đây là ba lối trong số đó.

| Lối thẳng | $x=1$ | $x=0{,}1$ | $x=0{,}01$ | $x=0{,}001$ |
|---|---:|---:|---:|---:|
| $y=x$ | 0,5 | 0,099 | 0,01 | 0,001 |
| $y=2x$ | 0,235 | 0,345 | 0,040 | 0,004 |
| $y=10x$ | 0,01 | 0,099 | 0,5 | 0,099 |

Trên lối thứ ba, mãi đến $x=0{,}01$ mới gặp gờ đất, nên cậu cho rằng đấy là một ụ chuột chũi. Đến $x=0{,}0001$ thì độ cao lại chỉ còn $0{,}01$. Vậy trên cả ba lối độ cao đều tiến đến $0$. Mà lối thẳng nào cũng thế. Trên đường thẳng $y=mx$, quy tắc trở thành

$$f(x,mx)=\frac{m^2x^3}{x^2+m^4x^4}=\frac{m^2x}{1+m^4x^2}$$

Mẫu số không bao giờ nhỏ hơn $1$, nên độ cao không bao giờ cách $0$ quá $m^2\lvert x\rvert$. Với $m$ cố định, số này tiến đến $0$ khi $x$ tiến đến $0$. Oliver đã thử hai mươi lối, còn đây là lý do cho tất cả các lối còn lại. Cậu kê bàn quanh cây cọc và đặt bát xúp lên bàn.

![Hình 2. Độ cao dọc theo ba lối thẳng. Từ trái sang phải, mỗi vạch lại gần cây cọc hơn mười lần. Mỗi lối vượt qua bờ đất một lần, sau đó hạ xuống 0.](figs/02-vi.svg)

## Lối đi của con dê

Bát xúp đổ xuống rãnh. Một chân bàn kênh lên đến nửa bước. Oliver lấy cái bàn nhỏ hơn, rồi lấy cái ghế đẩu, rồi lấy cái vung nồi, lần nào xúp cũng đổ y như thế. Còn trên sống bờ đất, chuông mắc trong chòm râu, con dê thong thả bước tới.

Sống bờ không thẳng. Đó là đường cong $x=y^2$, uốn quanh cây cọc như một chiếc móng ngựa. Thay vào quy tắc:

$$f(y^2,y)=\frac{y^2\cdot y^2}{y^4+y^4}=\frac12$$

| Con dê ở | $(4;\ 2)$ | $(1;\ 1)$ | $(1/4;\ 1/2)$ | $(1/100;\ 1/10)$ |
|---|---:|---:|---:|---:|
| Khoảng cách đến cây cọc | 4,47 | 1,41 | 0,56 | 0,10 |
| Độ cao | 1/2 | 1/2 | 1/2 | 1/2 |

Con dê đến gần cây cọc bao nhiêu cũng được mà chẳng hề đi xuống. Ở phía bên kia, dọc theo $x=-y^2$, đáy rãnh lúc nào cũng sâu $\frac12$. Vậy không vòng tròn nào đáp được mức một phần mười bước, và $0$ không phải là giới hạn.

Hay giới hạn là một số khác? Cũng không. Trong vòng tròn nào quanh cây cọc cũng có những chỗ trên lối của Oliver với độ cao gần $0$ bao nhiêu cũng được, và những chỗ trên lối của con dê với độ cao $\frac12$. Không có số $L$ nào cách cả hai chưa đến một phần mười. Vậy tại cây cọc, độ cao không có giới hạn.

![Hình 3. Bản đồ của bờ đất và cái rãnh. Con dê đi trên sống bờ. Mỗi lối thẳng đi xiên cắt sống bờ một lần rồi chạy bên cạnh bờ. Lối y = x/2 cắt sống bờ ở ngoài bản đồ, tại x = 4.](figs/03-vi.svg)

Đi bao nhiêu lối như thế, sao Oliver lại không nhận ra cả một bờ đất? Thật ra lối xiên nào của cậu cũng đã vượt qua nó. Lối $y=mx$ cắt sống bờ ở $x=\frac1{m^2}$. Với $m=10$, đó chính là cái ụ chuột chũi ở $x=0{,}01$. Sau đó lối đi chạy bên cạnh bờ, và độ cao giảm dần. Như vậy, mỗi lối thẳng có một vòng tròn riêng quanh cây cọc, trong vòng ấy độ cao giữ đúng mức bác đưa ra. Nhưng lối càng dốc về phía bắc thì vòng của nó càng nhỏ, và không vòng nào đủ nhỏ cho mọi lối. Càng gần cây cọc, bờ đất càng mỏng, còn chiều cao vẫn giữ nguyên.

![Hình 4. Ba nhát cắt ngang bờ đất và rãnh, cách cây cọc 1, 1/2 và 1/4 bước về phía bắc. Chiều cao giữ nguyên, chiều rộng thu hẹp lại.](figs/04-vi.svg)

Nhờ thế ta có một phép thử. Hàm số có giới hạn bằng $L$ tại điểm $a$ khi và chỉ khi độ cao tiến đến $L$ dọc theo mọi dãy điểm khác $a$ mà tiến đến $a$. Nếu giới hạn là $L$ thì vòng nào cũng chứa mọi chỗ về sau của dãy, nên độ cao ở đó đáp được mọi mức. Còn nếu $L$ không phải là giới hạn thì có một mức mà không vòng nào đáp được. Khi ấy trong vòng bán kính $1$ có một chỗ xấu, trong vòng bán kính $\frac12$ có một chỗ xấu, trong vòng bán kính $\frac13$ cũng có, và những chỗ ấy tiến đến $a$ trong khi độ cao cứ ở xa $L$. Muốn chứng tỏ không có giới hạn, chỉ cần hai dãy cho hai giới hạn khác nhau, chẳng hạn một dãy của Oliver và dãy của con dê.

::: {.verse}
**Cái bàn bên cây cọc**

| Oliver đi thẳng
| Từ đông rồi từ tây,
| Hai mươi lần thử đất:
| "Bằng phẳng lắm, bàn đây!"
|
| Con dê đi lối khác,
| Lững thững trên sống bờ.
| Bát xúp nằm dưới rãnh,
| Dê nhìn xuống, tỉnh bơ.
|
| Cậu đổi bàn bé xíu,
| Bờ đất vẫn còn kia.
| Bàn nhỏ bằng cái đĩa,
| Xúp vẫn chảy qua rìa.
:::

## Mọi lối cùng một lúc

Trước nhà có một cây cọc khác, và mặt đất quanh nó theo một quy tắc khác, cũng tính từ cây cọc ấy:

$$g(x,y)=\frac{x^2y}{x^2+y^2}$$

Alice chẳng đi thử lối nào. Cô nhìn phân số $\frac{x^2}{x^2+y^2}$. Đó là một phần chia cho toàn bộ, nên nằm giữa $0$ và $1$. Vậy độ cao, lên hay xuống, không vượt quá độ lớn của $y$, mà độ lớn của $y$ thì không vượt quá khoảng cách đến cây cọc:

$$\lvert g(x,y)\rvert\le\lvert y\rvert\le\sqrt{x^2+y^2}$$

Chẳng hạn ở $(3;\ 4)$, khoảng cách là $5$, độ cao là $\frac{36}{25}=1{,}44$. Nếu bác chăn cừu đưa ra mức một phần mười bước thì vòng bán kính một phần mười bước là một câu đáp. Nếu bác đưa ra mức $\varepsilon$ thì lấy bán kính $\varepsilon$ là được. Câu đáp này dùng được cho mọi lối cùng một lúc, thẳng hay cong, vì chỉ có khoảng cách là đáng kể. Vậy giới hạn là $0$. Muốn chứng tỏ có giới hạn, hãy tìm một chặn trên chỉ phụ thuộc vào khoảng cách.

![Hình 5. Độ cao ở trước nhà và ở sau nhà, vẽ theo khoảng cách đến cây cọc. Bên trái, mọi độ cao đều nằm giữa hai đường gặp nhau ở 0. Bên phải, ở gần cây cọc vẫn có mọi độ cao từ -1/2 đến 1/2.](figs/05-vi.svg)

Từ hôm ấy bác chăn cừu ăn xúp ở trước nhà.

## Chỉ xét những chỗ đáng ngờ

Nếu độ cao tại chỗ $a$ đúng bằng giới hạn của các độ cao quanh nó thì ta nói hàm số **liên tục** tại $a$. Nghĩa là ta càng đến gần $a$ thì độ cao càng gần $f(a)$. Tại cây cọc, quy tắc $g$ cho $\frac00$, mà đó không phải là một con số. Nhưng nếu bác chăn cừu cho độ cao ở đấy bằng $0$ thì mặt đất liên tục tại cây cọc. Còn ở sau nhà thì cho số nào cũng vô ích.

Có phải thử như thế ở từng chỗ của một đồng cỏ không? Không cần, vì nhìn vào phần lớn các quy tắc là thấy chúng được ghép từ những gì. Bản thân số $x$ và số $y$ đã liên tục: khi ta đi đến $a$, chúng tiến đến các tọa độ của $a$. Nhờ phép thử bằng dãy, mọi điều tập N1 biết về giới hạn của dãy số đều đúng cho độ cao. Tổng và tích của các hàm liên tục là hàm liên tục, thương cũng vậy ở mọi chỗ mà mẫu số khác $0$. Đưa kết quả của một quy tắc liên tục vào một quy tắc liên tục khác thì vẫn được một quy tắc liên tục. Các ánh xạ tuyến tính của Chương 1 cũng liên tục, vì chúng chỉ nhân và cộng, và khoảng cách $\lVert x\rVert$ cũng thế.

Với bờ đất, như vậy chỉ còn một chỗ phải xét. Tử số $xy^2$ và mẫu số $x^2+y^4$ được ghép từ các tích và tổng. Mẫu số chỉ bằng $0$ khi $x$ và $y$ cùng bằng $0$. Vậy mặt đất liên tục ở mọi chỗ trừ cây cọc, và chỉ cây cọc mới cần phải thử.

![Hình 6. Quy tắc của bờ đất được ghép như thế nào. Chỉ phép chia mới có thể gây chuyện, và chỉ ở một chỗ.](figs/06-vi.svg)

## Cỏ ướt

Ban đêm sương đọng ở những chỗ thấp. Sáng ra, mọi ngọn cỏ ở thấp hơn một độ cao $c$ nào đó đều ướt. Giả sử mặt đất liên tục ở mọi chỗ. Một con cừu đứng trên cỏ ướt thì từ chỗ nó lên đến $c$ vẫn còn chênh một chút. Hãy coi chút chênh lệch ấy là mức bác đưa ra. Câu đáp là một vòng tròn quanh con cừu mà trong đó cỏ cũng ướt. Vậy nó có một sợi dây, và tập hợp mọi chỗ ướt là tập mở.

Cũng như vậy, những chỗ cao hơn $c$ lập thành một tập mở. Còn lại là những chỗ cao đúng bằng $c$, tức là **đường mức**. Phần ở ngoài đường mức là một tập mở, nên đường mức là tập đóng. Đường mức gộp với các chỗ ướt cũng là tập đóng, vì phần còn lại gồm những chỗ cao hơn $c$, mà phần ấy là tập mở. Khoảng cách đến cọc giữa là một hàm liên tục. Vậy đồng cỏ, nơi khoảng cách nhỏ hơn $100$, là tập mở, còn hàng rào, nơi khoảng cách bằng $100$, là tập đóng, đúng như ta đã thấy bằng sợi dây ở truyện 2.1.

![Hình 7. Những chỗ ướt của một vùng trũng lập thành một tập mở. Con cừu nào đứng chỗ ướt cũng có một vòng tròn toàn cỏ ướt. Đường mức là tập đóng.](figs/07-vi.svg)

Nói chung, lấy $U$ là một tập mở các độ cao. Khi đó những chỗ có độ cao thuộc $U$ lập thành một tập mở, lý do cũng như với cỏ ướt. Với một tập đóng các độ cao, những chỗ ấy lập thành một tập đóng, vì các độ cao còn lại là một tập mở, nên phần ở ngoài cũng là một tập mở.

## Con đường đã đi

![Hình 8. Cần hỏi gì về một giới hạn, và theo thứ tự nào.](figs/08-vi.svg)

Quy tắc của ông nội vẫn nằm trong khung. Bên dưới giờ có thêm một dòng chữ của Oliver: nên đọc quy tắc trước khi bưng xúp ra.

Cũng hôm ấy, từ dưới làng gửi lên một cái gói, bên trong là một quả chuông vàng, phần thưởng cho con cừu đứng cao nhất đồng cỏ. Bác chăn cừu mừng lắm, rồi lại đâm ra nghĩ ngợi. Gặp con cừu nào bác cũng có thể hỏi xem có con khác đứng cao hơn không. Nhưng có chắc là có một chỗ cao nhất không? Đó là chuyện của truyện sau.

## Bí mật toán học

> **Giới hạn:** $f(x)\to L$ khi $x\to a$ nghĩa là với mỗi $\varepsilon>0$ có một $\delta>0$ sao cho $\lvert f(x)-L\rvert<\varepsilon$ với mọi $x$ thỏa mãn $0<\lVert x-a\rVert<\delta$.
>
> **Phép thử bằng dãy:** điều này đúng khi và chỉ khi $f(x_k)\to L$ với mọi dãy $x_k\to a$ mà $x_k\neq a$. Hai dãy cho hai giới hạn khác nhau là đủ để biết không có giới hạn.
>
> **Liên tục:** $f$ liên tục tại $a$ nếu $f(x)\to f(a)$ khi $x\to a$.
>
> **Ghép:** tổng, tích và hàm hợp của các hàm liên tục là hàm liên tục, thương cũng vậy ở những điểm mà mẫu số khác $0$. Một ánh xạ cho nhiều con số là liên tục khi và chỉ khi từng con số của nó liên tục.
>
> **Tập hợp từ hàm số:** nếu $f$ liên tục trên $\mathbb R^n$ thì $\{f<c\}$ là tập mở, còn $\{f\le c\}$ và $\{f=c\}$ là tập đóng.

Cách đọc các ký hiệu: ở đây $x$ và $a$ là những điểm, không phải những con số đơn lẻ. Chữ cái Hy Lạp $\varepsilon$, đọc là ép-xi-lon, là mức chênh lệch bác đưa ra, còn $\delta$, đọc là đen-ta, là bán kính của vòng tròn trong câu đáp. Dấu $0<$ loại chính điểm $a$ ra. Dấu ngoặc $\{f<c\}$ nghĩa là "mọi điểm có độ cao nhỏ hơn $c$". Hàm hợp là lấy kết quả của hàm này đưa vào hàm kia.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Giới hạn của hàm số | Cái bàn quanh cây cọc | Nói được mặt đất thế nào ở gần một chỗ |
| Các lối thẳng chưa đủ | Con dê trên sống bờ $x=y^2$ | Đừng vội tin hai mươi chuyến đi êm |
| Hai dãy | Oliver ở 0, con dê ở 1/2 | Chứng tỏ không có giới hạn |
| Chặn bằng khoảng cách | Vòng tròn ở trước nhà | Chứng tỏ có giới hạn cho mọi lối cùng một lúc |
| Liên tục, chỗ đáng ngờ | Đọc quy tắc trước khi bưng xúp ra | Chỉ phải thử ở chỗ mẫu số bằng 0 |
| Tập hợp từ hàm số | Cỏ ướt và đường mức | Nhận ra ngay tập mở và tập đóng |

## Thử nghĩ xem

1. Hàm số $\dfrac{x^3}{x^2+y^2}$ có giới hạn tại $(0;\ 0)$ không? Hãy tìm một chặn trên.
2. Hàm số $\dfrac{x^2-y^2}{x^2+y^2}$ có giới hạn tại $(0;\ 0)$ không? Hãy tìm hai lối đi.
3. Tập hợp mọi điểm có $x^2+y^4=1$ có đóng không? Có compact không?

::: {.answers}
**Lời giải.** 1. Có, giới hạn là $0$. Phân số $\frac{x^2}{x^2+y^2}$ nằm giữa $0$ và $1$, nên độ lớn của cả biểu thức không quá $\lvert x\rvert$, mà số này không quá khoảng cách. 2. Không. Đi từ phía đông, $y=0$, giá trị luôn là $1$. Đi từ phía bắc, $x=0$, giá trị luôn là $-1$. 3. Tập hợp ấy đóng, vì là một đường mức của một hàm liên tục. Vì $x^2\le1$ và $y^4\le1$ nên nó nằm trong một hình vuông quanh cây cọc, tức là bị chặn. Theo truyện 2.3, nó compact.
:::

## Ghi chú lịch sử

**Một ví dụ ở cuối sách.** Trong cuốn giáo trình giải tích của mình, Cauchy khẳng định rằng một hàm nhiều biến liên tục theo từng biến riêng rẽ thì cũng liên tục theo tất cả các biến cùng một lúc. Năm 1884, ở Torino ra đời một cuốn sách về phép tính vi phân của Angelo Genocchi, do Giuseppe Peano biên tập. Một ghi chú trong sách nêu đúng số trang của Cauchy và nói khẳng định ấy không chính xác. Một ví dụ khác trong sách là một hàm số có giới hạn $0$ dù ta tiến đến điểm đó theo hướng nào, vậy mà vẫn không có giới hạn. Đó đúng là chuyện của Oliver ở sau nhà.

*Nguồn: A. Genocchi, "Calcolo differenziale e principii di calcolo integrale, pubblicato con aggiunte dal Dr. Giuseppe Peano", Torino 1884, ghi chú cho mục 99, và mục 123.*

**Ai là người viết?** Genocchi không vui lắm với cuốn sách mang tên mình. Ông công khai tuyên bố rằng ông không tham gia biên soạn, và mọi công lao thuộc về "chàng trai trẻ xuất sắc, tiến sĩ Giuseppe Peano". Khi ấy Peano 26 tuổi. Về sau ông nổi tiếng với các tiên đề về số tự nhiên.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Giuseppe Peano", MacTutor.*
