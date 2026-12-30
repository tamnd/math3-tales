---
title: Một điểm gọi ra tất cả
form: 2
quote: "Con mèo đi đâu thì tôi đi đấy thôi. Hình học tự nó tìm đến."
by: "Một cuộn dây"
---

Con mèo Euclid tìm ra chỗ đóng cái đinh thứ hai mà chẳng hề hay biết. Cái lỗ tròn trên đầu hồi sắp thành ô cửa sổ, và cái vành gỗ mỏng của nó cần được đóng đinh, đinh nào cũng phải nằm đúng trên đường tròn. Bác Hollakarr kẻ hai đường thẳng qua tâm, một đường nằm ngang, một đường thẳng đứng. Chỗ của mỗi cái đinh là hai con số: sang phải bao nhiêu và lên cao bao nhiêu. Cây thước của bác có vạch mét, và giữa các vạch mét là những phân số với mẫu số tùy ý. Ở làng này không ai cắt đôi tấm ván nào, còn trên thước thì muốn khắc bao nhiêu vạch cũng được, miễn là còn chỗ.

Đường tròn là $x^2+y^2=2$. Cái đinh đầu tiên thì dễ, vì $1^2+1^2=2$, nên nó được đóng vào $(1;1)$. Oliver cầm thước đi tìm cái tiếp theo. Cậu sang phải $\frac{11}{10}$, nhưng độ cao ở chỗ ấy lại là một căn số chứ không phải phân số. Với $\frac{12}{10}$ và $\frac{13}{10}$ cũng vậy. Rồi cậu phải ngồi nghỉ.

Có một cuộn dây buộc vào cái đinh thứ nhất. Euclid trông thấy, vồ lấy, rồi đuổi cuộn dây chạy thẳng một mạch qua ô cửa. Có sẵn một điểm tốt trong tay, làm sao tìm ra những điểm khác?

## Điểm mà cây thước với tới

Một điểm được gọi là **điểm hữu tỉ** nếu cả hai tọa độ của nó đều hữu tỉ, tức là đều là phân số của hai số nguyên. "Hữu tỉ" có nghĩa là viết được thành tỉ số. Điểm $(\frac7{13};-\frac{17}{13})$ là điểm hữu tỉ, còn $(\sqrt2;0)$ thì không.

Oliver tin rằng gặp được điểm như thế là nhờ may mắn. Cậu bảo, đường tròn có vô số điểm, phân số thì chỗ nào cũng san sát, nên vạch càng mịn thì càng trúng nhiều. Chưa trúng thì lấy vạch mịn hơn. Lát nữa sẽ có một đường tròn khiến cậu phải nghĩ lại.

![Hình 1. Cái đinh đầu tiên và ba lần thử của Oliver. Phía trên mỗi vạch cậu chọn, đường tròn đều có một điểm, nhưng độ cao của điểm ấy là căn số.](figs/01-vi.svg)

## Con mèo đã đi đâu

Sợi dây chạy từ cái đinh $(1;1)$, và cứ sang phải một bước thì lên cao hai bước. Ta nói hệ số góc, hay độ dốc, của nó là $2$. Vậy một điểm trên dây là $(1+s;\,1+2s)$, trong đó $s$ là số bước sang phải; nếu $s$ âm thì đi sang trái. Khi nào điểm ấy nằm trên đường tròn?

$$(1+s)^2+(1+2s)^2=2$$

Nhân ra. Vế trái là $2+6s+5s^2$, và số $2$ ở đó khử mất số $2$ ở vế phải:

$$5s^2+6s=s(5s+6)=0$$

Một nghiệm là $s=0$, chính là cái đinh. Nghiệm kia là $s=-\frac65$, và nó cho điểm $(-\frac15;-\frac75)$. Hai bình phương là $\frac1{25}$ và $\frac{49}{25}$, cộng lại đúng bằng $2$. Con mèo đã chạy qua một điểm hữu tỉ rồi nằm luôn lên đó. (Nhân tiện, Oliver đã dừng sớm mất một vạch. Phía trên $\frac{14}{10}$, độ cao là $\frac15$.)

Vì sao kết quả là phân số chứ không phải một cái căn xấu xí? Vì số $2$ đã bị khử mất. Nó bị khử vì cái đinh nằm trên đường tròn. Sau đó số hạng nào cũng có $s$, ta đưa được một chữ $s$ ra ngoài, và cái còn lại là một phương trình không có bình phương. Một phương trình như thế, với các hệ số là phân số, thì nghiệm cũng là phân số.

![Hình 2. Những sợi dây kéo từ cái đinh ở (1; 1). Độ dốc nào là phân số thì cho thêm một điểm hữu tỉ.](figs/02-vi.svg)

Độ dốc $2$ chẳng có gì đặc biệt. Lấy bất kỳ phân số $t$ nào làm độ dốc, cũng cách ấy ta được $s=0$ hoặc $s=-\frac{2(1+t)}{1+t^2}$, lại là một phân số. Thế là cô bé Alice giành lại cuộn dây từ con mèo và lập một cái bảng.

| Độ dốc $t$ | $s$ | Cái đinh mới |
|---:|---:|---|
| $0$ | $-2$ | $(-1;\,1)$ |
| $\frac12$ | $-\frac{12}5$ | $(-\frac75;\,-\frac15)$ |
| $\frac13$ | $-\frac{12}5$ | $(-\frac75;\,\frac15)$ |
| $2$ | $-\frac65$ | $(-\frac15;\,-\frac75)$ |
| $3$ | $-\frac45$ | $(\frac15;\,-\frac75)$ |
| $5$ | $-\frac6{13}$ | $(\frac7{13};\,-\frac{17}{13})$ |

Có vô số độ dốc, nên có vô số cái đinh. Thế có sót cái nào không? Lấy bất kỳ điểm hữu tỉ nào của đường tròn, khác cái đinh đầu tiên, rồi kéo dây qua đó. Đoạn đi lên và đoạn sang phải đều là phân số, vậy độ dốc cũng là phân số, trừ khi sợi dây thẳng đứng. Điểm ấy vốn đã nằm sẵn trong danh sách. (Với độ dốc $-1$, sợi dây chỉ chạm đường tròn ngay tại cái đinh, và cả hai nghiệm $s$ đều bằng $0$.)

::: {.verse}
**Môn hình học của mèo**

| Mèo đen vồ cuộn dây lăn,
| Tưởng là chú chuột, đuổi săn không tha.
| Chạy sang tận phía bên xa,
| Cắt ngang vành cửa, hiện ra điểm này.
| "Điểm đâu?" cả bọn hỏi ngay,
| Mèo nằm đè kín, lăn quay ngủ khò.
| Ai mang thước đến mà đo,
| Vuốt mèo trước đã, đợi cho mèo rời.
:::

## Sợi dây cần những gì

Cách này không chỉ dùng cho đường tròn. Một đường cong có phương trình bậc hai được gọi là **đường conic**. Trong phương trình có thể có $x^2$, $y^2$ và tích $xy$, nhưng không có gì cao hơn. Đường tròn là conic, hình bầu dục cũng vậy, và cả đường bay của củ khoai tây bị ném đi. Nếu có sẵn một điểm hữu tỉ trên đường conic thì mỗi sợi dây kéo từ đó, với độ dốc hữu tỉ, sẽ tìm ra thêm một điểm nữa, trừ khi sợi dây chỉ chạm đường cong tại chính điểm ấy.

Nhưng nó cần đủ mọi thứ ta vừa dùng. Cái đinh đầu tiên phải hữu tỉ. Độ dốc phải hữu tỉ. Và bậc của phương trình phải là hai, để khi đưa một chữ $s$ ra ngoài thì chỉ còn lại một phương trình đơn giản. Nếu có lập phương, cái còn lại vẫn chứa bình phương, và nghiệm có thể lại xấu xí. Sau cùng, đường cong không được là hai đường thẳng ghép lại, vì khi ấy sợi dây có thể chạy dọc theo một đường mà chẳng bao giờ rời ra.

Điều này có chỗ dùng. Khi máy tính xoay một hình, nó nhân với hai số, là tọa độ của một điểm trên đường tròn bán kính $1$. Nếu ta chọn một điểm hữu tỉ, chẳng hạn $(\frac35;\frac45)$, thì phân số vẫn là phân số, không phải làm tròn gì cả. Mà độ dốc muốn là phân số nào cũng được, nên gần góc xoay ta cần bao giờ cũng có một điểm hữu tỉ, gần bao nhiêu tùy ý.

![Hình 3. Một hình vuông được xoay bằng điểm (3/5; 4/5). Các đỉnh đều nằm ở số nguyên, cả trước lẫn sau khi xoay.](figs/03-vi.svg)

## Ô cửa không nhận đinh

Ở đầu hồi bên kia có cái lỗ thứ hai, lớn hơn một chút, $x^2+y^2=3$. Giờ thì Oliver đã biết cách làm. Cậu chỉ còn thiếu cái đinh đầu tiên. Cậu thử với phần mười, rồi phần trăm. Rồi cậu xin một cây thước có vạch phần nghìn, và sau đó thì cậu xin ăn tối.

Alice thử xem nếu có một cái đinh thì điều đó có nghĩa là gì. Hai phân số có thể viết với cùng một mẫu số $Z$, thành $\frac XZ$ và $\frac YZ$. Rút gọn hết mức thì $X$, $Y$, $Z$ không còn ước chung. Bây giờ nhân với $Z^2$:

$$X^2+Y^2=3Z^2$$

Vậy cuộc tìm kiếm với bao nhiêu phần nghìn ấy hóa ra là một câu hỏi về số nguyên. Mà với số nguyên thì ta xét được số dư. Một bình phương chia cho $3$ thì dư $0$ hoặc $1$, không bao giờ dư $2$. Cho nên $X^2+Y^2$ chỉ chia hết cho $3$ khi cả hai bình phương đều dư $0$, nghĩa là $3$ là ước của $X$ và của $Y$. Nhưng khi ấy $9$ là ước của $X^2+Y^2$, nên $9$ là ước của $3Z^2$, nên $3$ cũng là ước của $Z$. Cả ba số có ước chung là $3$, mà ta thì đã bỏ hết ước chung từ trước. Vậy không có bộ $X$, $Y$, $Z$ nào như thế.

Trên đường tròn này có vô số điểm, và giữa hai điểm bất kỳ lại còn điểm nữa. Thế mà không điểm nào có hai tọa độ hữu tỉ. Nó lách qua giữa mọi vạch của mọi cây thước trên đời. Oliver tin rằng vạch cứ mịn dần thì cuối cùng phải trúng, và niềm tin ấy sai trên cả đường tròn cùng một lúc.

![Hình 4. Đường tròn x² + y² = 2 trên lưới phần năm, và đường tròn x² + y² = 3 trên cùng lưới ấy. Đường thứ nhất đi qua mười hai mắt lưới, đường thứ hai không qua mắt nào.](figs/04-vi.svg)

## Một câu hỏi nên hỏi trước

Vậy có hai loại đường tròn: loại có vô số điểm hữu tỉ và loại chẳng có điểm nào. Với $n$ nào thì $x^2+y^2=n$ có điểm như thế? Hãy xem các số nguyên tố $n$.

| Đường tròn | Cái đinh đầu tiên | Có bình phương nào cộng thêm $1$ thì chia hết cho $n$ không? |
|---|---|---|
| $x^2+y^2=5$ | $(1;2)$ | có: $4+1=5$ |
| $x^2+y^2=7$ | không có | không có: bình phương dư $0,1,2,4$, chẳng bao giờ dư $6$ |
| $x^2+y^2=11$ | không có | không có: bình phương dư $0,1,3,4,5,9$, chẳng bao giờ dư $10$ |
| $x^2+y^2=13$ | $(2;3)$ | có: $25+1=2\cdot13$ |

Nếu có đinh thì $X^2+Y^2$ là bội của $n$, và từ đó ta làm ra được một bình phương mà cộng thêm $1$ thì chia hết cho $n$. Lấy $2^2+3^2=13$ làm ví dụ. Nhân cả hai số với $9$, vì $3\cdot9=27$ chia cho $13$ dư $1$. Số kia thành $18$, dư $5$. Và $5^2+1^2=26$ lại là bội của $13$. Khi $n$ là số nguyên tố, với mỗi $Y$ không chia hết cho $n$ đều có một số trợ giúp như số $9$ này. (Nếu $Y$ là bội của $n$ thì $X$ và $Z$ cũng vậy, như với số $3$, và điều đó không thể xảy ra.) Vậy ở đâu không có bình phương như thế thì ở đó không có đinh. Điều bất ngờ là chiều ngược lại: ở đâu có bình phương ấy thì ở đó có một cái đinh. Chiều này khó hơn nhiều, và ở đây ta tin theo sách.

Với mọi phương trình $aX^2+bY^2+cZ^2=0$ có hệ số nguyên khác $0$ thì cũng thế. (Với đường tròn có số $3$ thì $a=1$, $b=1$, $c=-3$.) Trước hết hãy bỏ hết các bình phương và ước chung, cho đến khi không có hai số nào trong $a$, $b$, $c$ chung nhau một số nguyên tố. Sau đó chỉ còn vài phép thử. Ba dấu không được giống nhau cả. Rồi lấy một số nguyên tố $p$ là ước của một trong ba hệ số. Số hạng có hệ số ấy lúc nào cũng là bội của $p$, nên tổng hai số hạng kia cũng phải là bội của $p$. Phép thử được qua nếu chuyện đó xảy ra được với hai ẩn không chia hết cho $p$. Hỏng một phép thử là khỏi phải tìm. Qua được mọi phép thử thì có nghiệm khác $0,0,0$. Đó là **định lý Legendre**.

Hãy thử với $X^2+2Y^2=11Z^2$. Ba dấu là $+$, $+$, $-$, vậy là được. Số nguyên tố $2$ là ước của số hạng giữa, nên $X^2-11Z^2$ phải là số chẵn, và $X=Z=1$ cho $-10$. Số nguyên tố $11$ là ước của số hạng cuối, nên $X^2+2Y^2$ phải là bội của $11$, và $X=3$, $Y=1$ cho $11$. Mọi phép thử đều qua, vậy phải có nghiệm, và ở đây nó nằm rất gần: $3^2+2\cdot1^2=11\cdot1^2$. Bây giờ đến $X^2+Y^2=3Z^2$. Số $3$ đòi hai bình phương có tổng là bội của $3$, trong khi cả $X$ lẫn $Y$ đều không chia hết cho $3$. Nhưng khi ấy mỗi bình phương dư $1$, cộng lại dư $2$. Phép thử này hỏng.

![Hình 5. Năm phương trình và các phép thử của chúng. Dấu tích là qua được phép thử. Có một ô bị gạch thì khỏi cần đi tìm. Phương trình qua được mọi phép thử thì có nghiệm.](figs/05-vi.svg)

Thử nghĩ xem ta đỡ được bao nhiêu công. Đi tìm trong mọi phân số thì tìm mãi không hết. Còn các phép thử thì có lúc xong, vì chỉ có vài số nguyên tố là ước của $a$, $b$ hoặc $c$. Chỉ cần những phép thử nhỏ ở từng số nguyên tố và một cái liếc nhìn dấu là trả lời được câu hỏi lớn. Đó là **nguyên lý Hasse**. Nguyên lý này đúng với các phương trình gồm toàn bình phương. Với lập phương thì có khi sai: $3X^3+4Y^3+5Z^3=0$ qua được mọi phép thử mà vẫn không có nghiệm nào ngoài $0,0,0$.

## Con đường đã đi

![Hình 6. Trước hết hỏi các số nguyên tố, rồi tìm một cái đinh, rồi thả mèo.](figs/06-vi.svg)

Bác Hollakarr đóng vành cửa thứ nhất bằng mười hai cái đinh. Đến cửa thứ hai thì bác dùng keo.

::: {.verse}
**Hỏi thăm ông số Ba**

| Đo bằng phần mười nhé,
| Rồi phần trăm, phần nghìn,
| Thước mòn, lưng cũng mỏi,
| Chẳng chỗ nào lọt đinh.
|
| Điểm nhiều như cá biển,
| Mà đinh đóng chẳng xong.
| Hỏi thăm ông số Ba,
| Ông lắc đầu: "Đừng mong!
|
| Hai bình phương cộng lại
| Muốn chia hết cho ta,
| Thì mỗi số đều phải
| Chia hết sẵn cho ba."
:::

Ăn tối xong, Oliver ngồi vào bàn với hộp khối gỗ. Cậu ngán những thứ tròn trịa lắm rồi. Cậu xếp một hình vuông năm nhân năm, trong tay còn thừa hai khối. Cậu đẩy qua đẩy lại, chồng lên chồng xuống, thế rồi hai mươi lăm khối và hai khối bỗng thành một khối lập phương, ba nhân ba nhân ba, không hở chỗ nào. Một hình vuông thêm hai thì thành khối lập phương! Cậu gọi con mèo, để nó chạy đi tìm cái tiếp theo. Nhưng đường cong này có lập phương trong phương trình, và sợi dây chẳng bám vào đâu được. Vậy tìm cái tiếp theo bằng cách nào, và liệu có cái tiếp theo không?

## Bí mật toán học

> **Điểm hữu tỉ** của một đường cong là điểm trên đường ấy có hai tọa độ hữu tỉ. **Đường conic** là đường cong cho bởi một phương trình bậc $2$.
>
> **Một điểm cho tất cả.** Cho một đường conic có hệ số hữu tỉ, không phải là hai đường thẳng, và có một điểm hữu tỉ $P$. Khi đó mỗi đường thẳng qua $P$ với hệ số góc hữu tỉ, cũng như đường thẳng đứng, cắt conic tại nhiều nhất một điểm nữa, và điểm này hữu tỉ. Mọi điểm hữu tỉ khác $P$ đều tìm được bằng cách này.
>
> **Định lý Legendre.** Cho $a,b,c$ là các số nguyên khác $0$, không chứa bình phương, đôi một nguyên tố cùng nhau. Khi đó $aX^2+bY^2+cZ^2=0$ có nghiệm khác $(0;0;0)$ khi và chỉ khi $a,b,c$ không cùng dấu và
> $$-bc,\quad -ca,\quad -ab$$
> lần lượt là bình phương modulo $|a|$, $|b|$, $|c|$.

Cách đọc các ký hiệu: "không chứa bình phương" nghĩa là không có bình phương nào ngoài $1$ là ước của số đó. "Bình phương modulo $|c|$" nghĩa là có một bình phương cho cùng số dư với số ấy khi chia cho $c$ đã bỏ dấu. Với $X^2+Y^2-3Z^2=0$, điều kiện cuối hỏi $-1$ có phải là bình phương modulo $3$ không, và câu trả lời là không.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Điểm hữu tỉ | Cái đinh mà cây thước với tới | Đổi chuyện số nguyên thành hình học |
| Sợi dây có độ dốc $t$ | Đường con mèo chạy | Từ một điểm đi đến mọi điểm khác |
| Số $2$ bị khử | Đưa được một chữ $s$ ra ngoài | Hiểu vì sao không hiện ra căn |
| Không có điểm đầu tiên | Ô cửa phải dán keo | Thấy rằng vạch mịn hơn cũng vô ích |
| Định lý Legendre | Các phép thử ở số nguyên tố | Biết trước khi đi tìm |
| Nguyên lý Hasse | Mọi cửa nhỏ mở thì cửa lớn mở | Đúng với bình phương, có khi sai với lập phương |

## Thử nghĩ xem

1. Từ cái đinh $(1;1)$, lấy độ dốc $t=-2$. Bạn tìm được cái đinh nào trên $x^2+y^2=2$?
2. Đường tròn $x^2+y^2=5$ có cái đinh $(1;2)$. Kéo từ đó một sợi dây có độ dốc $1$. Nó gặp lại đường tròn ở đâu?
3. Đường tròn $x^2+y^2=21$ có điểm hữu tỉ không? Hãy hỏi số $3$.

::: {.answers}
**Lời giải.** 1. Ở đây $s=-\frac{2(1-2)}{1+4}=\frac25$, vậy cái đinh là $(\frac75;\frac15)$. Hai bình phương là $\frac{49}{25}$ và $\frac1{25}$. 2. Từ $(1+s)^2+(2+s)^2=5$ ta có $2s^2+6s=0$, vậy $s=-3$ và điểm ấy là $(-2;-1)$. 3. Không. Từ $X^2+Y^2=21Z^2$ suy ra $3$ là ước của $X$ và $Y$. Khi đó $9$ là ước của $21Z^2$, mà trong $21$ chỉ có một số $3$, nên $3$ là ước của $Z$. Vậy ba số luôn có ước chung, và điều đó không thể xảy ra.
:::

## Ghi chú lịch sử

**Sợi dây khi chưa có sợi dây.** Diophantus thành Alexandria đã làm tất cả những việc này mà không cần hình vẽ. Trong bài toán thứ chín của quyển hai, ông lấy số $13=2^2+3^2$ và muốn tách nó thành hai bình phương khác. Ông gọi cạnh thứ nhất là $x+2$, cạnh thứ hai là $2x-3$, cộng hai bình phương lại, và số $13$ ở hai vế khử nhau. Phần còn lại cho $x=\frac85$, và hai cạnh là $\frac{18}5$ và $\frac15$. Đó chính là sợi dây của chúng ta, kéo từ một cái đinh với độ dốc $2$, chỉ có điều chưa ai vẽ đường tròn cho nó.

*Nguồn: T. Heath, "Diophantus of Alexandria", in lần thứ hai, Cambridge 1910, quyển II, bài toán 9.*

**Nguyên lý ra đời vào tháng Mười.** Năm 1920, Helmut Hasse rời Göttingen đến Marburg học với Kurt Hensel. Tháng Mười năm ấy, ông tìm ra nguyên lý ngày nay mang tên ông: một phương trình gồm toàn bình phương, nếu qua được phép thử ở mọi số nguyên tố và có nghiệm là số thực, thì cũng có nghiệm là phân số. Nguyên lý ấy trở thành một phần luận án của ông năm 1921. Còn Legendre thì ngay từ năm 1785 đã viết về những phương trình như vậy. Hai cái tên nằm cạnh nhau trong sổ tay của Alice cách nhau hơn một thế kỷ.

*Nguồn: MacTutor History of Mathematics, các bài về Helmut Hasse và Adrien-Marie Legendre, Đại học St Andrews.*
