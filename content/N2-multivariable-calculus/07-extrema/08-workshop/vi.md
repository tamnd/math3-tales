---
title: Xưởng thực hành ở Nhà Gỗ Tròn
form: 2
quote: "Thả đâu thì tôi lăn một lúc rồi nằm đấy. Ở nhà này người ta gọi thế là nghiên cứu."
by: "Một hạt đậu khô, khi được hỏi làm nghề gì"
---

Từ ngày giáo sư Abel nhận việc lấy nước, Nhà Gỗ Tròn thong thả hẳn. Ông giữ nguyên hệ số bước $0{,}01$ của mình nên ít khi về trước bữa tối. Vì thế buổi chiều cái bàn bếp bỏ trống, và Alice với Oliver bày lên đó mọi thứ mà nhà bếp cho mượn được: giấy kẻ ô, một cái vỉ trứng, một hạt đậu khô, một cái que xiên, và một ống khoai tây chiên lát mà chẳng ai dám chắc còn được bao lâu.

## Phòng thí nghiệm

### 1. Năm tấm thẻ

Trong truyện vừa rồi, mỗi người chọn một hệ số bước rồi giữ mãi. Bây giờ bạn được chọn lại trước mỗi bước. Thung lũng thì vẫn vậy: bạn xuất phát từ $(4;\ 1)$, một đơn vị là $100$ mét, và bạn đứng cao hơn giếng $130$ mét. Trên bản đồ, các đường cao hơn giếng $5$, $20$, $45$, $80$ và $125$ mét. Bạn có năm tấm thẻ ghi các hệ số $0{,}05$; $0{,}1$; $0{,}2$; $0{,}5$ và $1$, thẻ nào dùng mấy lần cũng được. Sau mười bước thì trời tối.

::: {.play #card-walk}
![](figs/01-vi.svg)

**Ít nhất bao nhiêu bước thì đến đúng cái giếng, và những tấm thẻ nào có thể vứt đi?** Hãy nói to cả hai câu trả lời rồi mới chọn tấm thẻ đầu tiên.

Không có máy thì làm trên giấy. Viết năm hệ số lên năm mảnh giấy, rồi ghi lại chỗ đứng của bạn, $x=4$ và $y=1$. Mỗi bước, chọn một mảnh $t$, nhân $x$ với $1-t$, nhân $y$ với $1-10t$, và chấm chỗ mới lên giấy kẻ ô. Hai người có thể thi với nhau, ai ít bước hơn thì thắng.
:::

Đây là kết quả. Đoán xong hãy đọc.

| Các tấm thẻ | Cuối cùng đứng ở đâu | Cao hơn giếng |
|---|---|---:|
| mười lần $0{,}05$ | khoảng $(2{,}39;\ 0{,}001)$ | khoảng 29 m |
| mười lần $0{,}1$ | khoảng $(1{,}39;\ 0)$ | khoảng 10 m |
| mười lần $0{,}2$ | khoảng $(0{,}43;\ 1)$ | khoảng 51 m |
| $0{,}1$ rồi $1$ | $(0;\ 0)$ | 0 m |
| $1$ rồi $0{,}1$ | $(0;\ 0)$ | 0 m |

Hai bước là đủ, và tấm thẻ trông tệ nhất lại là một trong hai tấm cần dùng. Với hệ số $0{,}1$, thừa số của $y$ là $1-10\cdot0{,}1=0$, nên chỉ một bước là xong hướng dốc. Với hệ số $1$, thừa số của $x$ là $1-1=0$, nên xong hướng thoai thoải. Từ đó về sau, số $0$ vẫn là số $0$, dù có nhân thêm gì. Còn một bước thì không bao giờ đủ, vì không có số $t$ nào làm cả hai thừa số bằng $0$.

Vậy có thể vứt đi ba tấm còn lại. Với $0{,}05$; $0{,}2$ và $0{,}5$, không thừa số nào bằng $0$. Chúng cùng lắm chỉ đưa bạn đến gần hơn, chứ không bao giờ đến đúng cái giếng. Lối đi nào đến đúng giếng cũng phải dùng cả $0{,}1$ lẫn $1$.

Lối đi thứ hai đáng để xem kỹ. Dùng thẻ $1$ trước thì bạn đặt chân xuống $(0;\ -9)$, và chỗ đó cao hơn giếng những $4050$ mét. Bước tiếp theo đưa thẳng về giếng. Một hệ số mà cứ giữ mãi thì hỏng hết, lại có thể rất đúng khi chỉ dùng một lần.

Sao không ai đi luôn như thế? Hai hệ số tốt ấy là $1$ chia cho hai độ cong, $\frac1{10}$ và $\frac11$, nên phải biết độ cong mới chọn được. Trong sương mù thì không ai biết.

### 2. Đếm trên vỉ trứng

Lấy một cái vỉ trứng không còn trứng, cỡ nào cũng được, và một hạt đậu khô. Thả hạt đậu ở nhiều nơi khác nhau. Trong hõm thì nó nằm yên. Từ cái chóp nhô lên giữa bốn hõm, nó lăn xuống về mọi phía. Giữa hai hõm cạnh nhau có một chỗ mà từ đó hạt đậu lăn xuống hõm này hoặc hõm kia, nhưng nếu đẩy nhẹ nó về phía một cái chóp thì nó lăn trở lại. Đó là đèo.

![Hình 1. Vỉ sáu quả trứng. Đèo nằm giữa hai hõm cạnh nhau, chóp nằm giữa bốn hõm.](figs/02-vi.svg)

Hãy đếm số hõm, số đèo và số chóp trên vỉ của bạn. Đừng tính mép vỉ, vì đến đó là hết đất. Rồi lấy số hõm trừ số đèo cộng số chóp. Một người bạn có cái vỉ cỡ khác thì sẽ được bao nhiêu? Đoán đi rồi hãy đọc tiếp.

| Cái vỉ | Hõm | Đèo | Chóp | Hõm − đèo + chóp |
|---|---:|---:|---:|---:|
| 2 hàng, mỗi hàng 3 | 6 | 7 | 2 | 1 |
| 2 hàng, mỗi hàng 5 | 10 | 13 | 4 | 1 |
| 5 hàng, mỗi hàng 6 | 30 | 49 | 20 | 1 |

Bao giờ cũng ra $1$. Hãy bắt đầu với một hàng $m$ hõm. Nó có $m-1$ đèo, không có chóp, và $m-(m-1)=1$. Bây giờ ghép thêm hàng thứ hai. Có thêm $m$ hõm, thêm $m$ đèo nối với hàng cũ và $m-1$ đèo trong hàng mới, lại thêm $m-1$ chóp. Tính gộp lại là

$$m-\bigl(m+(m-1)\bigr)+(m-1)=0.$$

Vậy thêm một hàng thì kết quả không đổi, thêm hàng nữa cũng thế. Đèo không phải thứ hiếm hoi lạc vào giữa các hõm và các chóp. Vỉ nào nhiều hõm và chóp hơn thì cũng phải nhiều đèo hơn, và không cần nhìn cũng nói được là bao nhiêu.

### 3. Que xiên trên miếng khoai tây

Cần có một miếng khoai tây chiên loại đựng trong ống, cong như cái yên ngựa, và một cái que xiên thẳng và mảnh. Đặt miếng khoai lên bàn sao cho hai đầu dài chĩa lên trời. Gác que lên, lúc nào cũng qua điểm giữa, rồi xoay chầm chậm từ chiều dọc sang chiều ngang. Có bao nhiêu hướng mà cả chiều dài que nằm sát miếng khoai, không hở chỗ nào?

Đây là kết quả. Hãy thử xong rồi đọc, và nhớ đọc trước khi có người ăn mất dụng cụ.

| Hướng của que | Que tựa vào đâu | Độ cong của miếng khoai theo hướng ấy |
|---|---|---|
| dọc | hai đầu, ở giữa hở | dương |
| ngang | điểm giữa, hai đầu bỏ trống | âm |
| chéo, có hai hướng | suốt chiều dài | bằng 0 |

![Hình 2. Que theo ba hướng, bên dưới mỗi hình là mặt cắt dọc theo que. Chấm đen cho thấy que chạm miếng khoai ở đâu: hai đầu, điểm giữa, hay suốt chiều dài.](figs/03-vi.svg)

Khi que xoay, độ cong ở phía dưới nó đi từ một số dương đến một số âm. Nó thay đổi không có bước nhảy, nên dọc đường phải có lúc bằng $0$. Với một dạng toàn phương, độ cao trên lối đi thẳng qua điểm giữa bằng $t^2$ nhân với một số cố định. Nếu số ấy bằng $0$ thì cả lối đi nằm ngang và thẳng băng. Xoay về phía bên kia của chiều dọc thì cũng gặp y như vậy. Cho nên cái yên nào là dạng toàn phương cũng có đúng hai hướng như thế, còn cái bát thì không có hướng nào. Trong truyện thứ hai, canh đã chảy ra ở khoảng giữa hai hướng này, về phía thấp. Miếng khoai thật chỉ gần giống một dạng toàn phương, nên có thể vẫn còn một khe hở nhỏ.

## Câu đố

Ba câu đầu chỉ cần một cây bút chì, năm câu sau cần thêm chút kiên nhẫn. Câu thứ chín khó hơn hẳn và phải dùng đến phần Bí mật toán học của truyện thứ bảy, để dành hôm khác làm cũng được.

1. Ba mặt đất cùng có độ cao $0$ tại $(0;\ 0)$: $x^2+4xy+y^2$, $3x^2+2xy+y^2$ và $-x^2+xy-y^2$. Mặt nào là cái mũ, mặt nào là cái bát, mặt nào là cái yên?
2. Tìm hai nơi nằm ngang của $x^3-3x+y^2$ và cho biết mỗi nơi thuộc loại nào. Nơi thấp hơn có phải chỗ thấp nhất của cả vùng không?
3. Con dê đứng trên một bãi chăn tròn bán kính $1$, độ cao là $x^2+xy+y^2$. Chỗ nào thấp nhất, chỗ nào cao nhất? Trên hàng rào có thể viết $x=\cos u$ và $y=\sin u$, và $\cos u\,\sin u=\frac12\sin2u$.
4. Bốn cây cọc đứng ở bốn góc một hình vuông. Tại $(0;\ 0)$ cọc cao $1$, tại $(1;\ 0)$ và $(0;\ 1)$ cao $2$, tại $(1;\ 1)$ cao $5$. Tìm tấm ván $p+qx+ry$ tốt nhất. Bạn thấy điều gì lạ ở bốn độ lệch?
5. Tìm các nơi nằm ngang của $x^4+y^4-4xy$ và loại của chúng. Sau đó, không dùng độ cong, hãy chứng tỏ rằng độ cao không ở đâu dưới $-2$. Gợi ý: thử với bình phương của $x^2-1$, $y^2-1$ và $x-y$.
6. Con dê sắp có một cái hộp đựng thức ăn không nắp. Hộp phải chứa được $32$ lít và tốn ít gỗ nhất. Hộp dài, rộng và cao bao nhiêu? Một lít là một khối lập phương cạnh $1$ đề-xi-mét.
7. Với ba ẩn, cho $f(x,y,z)=x^2+2y^2+3z^2+2xy+2yz-2z$. Tìm giá trị nhỏ nhất và nơi đạt được nó. Chỉ cần các bình phương là đủ.
8. Trên một mặt đất lồi có hai nơi cùng thấp nhất. Có thể nói gì về đường thẳng nối hai nơi ấy?
9. Mặt đất $(1-x)^2+100(y-x^2)^2$ có một cái máng cong chạy theo $y=x^2$. Chỗ thấp nhất ở đâu? Độ cong ở đó là $802$ về phía đông, $200$ về phía bắc, và độ cong hỗn hợp là $-400$. Ở gần đó, hệ số bước cố định được phép lớn đến đâu, và với hệ số tốt nhất thì khoảng bao nhiêu bước mới bớt được một nửa quãng đường?

::: {.answers}
**Lời giải.**

1. Số $ac-b^2$ quyết định, trong đó $a$ và $c$ đứng trước các bình phương, còn $b$ bằng một nửa số đứng trước $xy$. Mặt thứ nhất cho $1-4=-3$, là cái yên. Mặt thứ hai cho $3-1=2$ với $a=3>0$, là cái bát. Mặt thứ ba cho $1-\frac14=\frac34$ với $a=-1<0$, là cái mũ.
2. Hai độ dốc là $3x^2-3$ và $2y$, nên hai nơi ấy là $(1;\ 0)$ và $(-1;\ 0)$. Độ cong về phía đông là $a=6x$, về phía bắc là $c=2$, còn độ cong hỗn hợp là $b=0$. Vậy $ac-b^2=12x$.

   Tại $(1;\ 0)$ số ấy là $12$ với $a=6>0$, đó là chỗ trũng với độ cao $-2$. Tại $(-1;\ 0)$ số ấy là $-12$, đó là điểm yên ngựa với độ cao $2$.

   Chỗ trũng ấy không phải chỗ thấp nhất của cả vùng: tại $(-3;\ 0)$ độ cao là $-18$, và càng về tây càng xuống mãi.
3. Ở phía trong, hai độ dốc $2x+y$ và $x+2y$ chỉ cùng bằng $0$ tại $(0;\ 0)$, và độ cao ở đó là $0$. Trên hàng rào độ cao là $1+\frac12\sin2u$, từ $\frac12$ đến $\frac32$. Vậy chỗ thấp nhất là điểm giữa, còn cao nhất là hai chỗ trên hàng rào có $\sin2u=1$, tức là $x=y=\frac1{\sqrt2}$ và $x=y=-\frac1{\sqrt2}$. Cả hai có độ cao $\frac32$.
4. Tấm ván là $\frac12+2x+2y$. Các độ lệch, lấy cọc trừ ván, là $\frac12;-\frac12;-\frac12;\frac12$, tổng bình phương bằng $1$. Cả bốn đều lớn như nhau, chỉ khác dấu.

   Đó không phải chuyện tình cờ. Lấy bốn cọc theo thứ tự $(0;\ 0)$, $(1;\ 0)$, $(0;\ 1)$, $(1;\ 1)$ và gọi bốn độ lệch là $m_1,m_2,m_3,m_4$. Như trong truyện thứ sáu, với tấm ván tốt nhất thì có nâng hay nghiêng thêm cũng không tốt hơn được nữa. Nâng ván cho ta $m_1+m_2+m_3+m_4=0$. Nghiêng ván về hướng đông chỉ đụng đến các cọc có $x=1$ và cho ta $m_2+m_4=0$. Nghiêng về hướng bắc cho ta $m_3+m_4=0$.

   Suy ra $m_2=m_3=-m_4$, rồi $m_1=m_4$. Vậy bốn độ lệch luôn là một bội của $(1;-1;-1;1)$, dù bốn cây cọc cao bao nhiêu.
5. Hai độ dốc $4x^3-4y$ và $4y^3-4x$ bằng $0$ khi $y=x^3$ và $x=y^3$, suy ra $x=x^9$, nên $x$ là $0$, $1$ hoặc $-1$.

   Tại $(0;\ 0)$, số $ac-b^2$ là $0\cdot0-(-4)^2=-16$, đó là điểm yên ngựa. Tại $(1;\ 1)$ và $(-1;\ -1)$ nó là $12\cdot12-16=128$ với $a=12>0$, cả hai là chỗ trũng với độ cao $-2$.

   Còn $(x^2-1)^2+(y^2-1)^2+2(x-y)^2-2$ khai triển ra đúng công thức đã cho. Ba bình phương không bao giờ âm, nên độ cao ít nhất là $-2$.
6. Gọi hai cạnh đáy là $x$ và $y$ thì hộp cao $32/(xy)$, và diện tích gỗ là $xy+64/x+64/y$. Hai độ dốc bằng $0$ khi $y=64/x^2$ và $x=64/y^2$, suy ra $x=y=4$, và hộp cao $2$. Cần $48$ đề-xi-mét vuông gỗ. Hai độ cong là $2$ và $2$, độ cong hỗn hợp là $1$, mà $4-1=3>0$, nên đây là chỗ trũng.

   Đó cũng là chỗ thấp nhất của cả miền. Hãy chỉ giữ lại những nơi mà không số nào trong $xy$, $64/x$, $64/y$ lớn hơn $100$. Tập này đóng và bị chặn nên có chỗ thấp nhất. Trên biên của nó và ở ngoài nó, diện tích gỗ ít nhất là $100$, vậy chỗ thấp nhất nằm ở phía trong, mà nơi nằm ngang thì chỉ có một.
7. Công thức bằng $(x+y)^2+(y+z)^2+2(z-\frac12)^2-\frac12$. Giá trị nhỏ nhất là $-\frac12$. Mọi bình phương cùng bằng $0$ chỉ khi $z=\frac12$, $y=-\frac12$, $x=\frac12$.
8. Mọi nơi trên đường ấy cũng thấp nhất. Sợi dây căng giữa hai nơi nằm ngang, đúng ở độ cao thấp nhất. Mặt đất ở quãng giữa không cao hơn dây, mà cũng không thể thấp hơn độ cao thấp nhất. Vậy nó nằm đúng sát dây.
9. Hai bình phương cùng bằng $0$ tại $(1;\ 1)$, và độ cao ở đó là $0$.

   Xét mọi hướng thì độ cong lớn nhất và nhỏ nhất là hai trị riêng của ma trận có hai hàng $(802;-400)$ và $(-400;200)$. Tổng của chúng là $1002$, tích là $802\cdot200-400^2=400$, nên chúng khoảng $1001{,}6$ và $0{,}4$.

   Hệ số bước cố định phải nhỏ hơn $2/1001{,}6$, khoảng $0{,}002$. Hệ số tốt nhất cho thừa số $(1001{,}6-0{,}4)/1002$, khoảng $0{,}9992$ mỗi bước, và phải khoảng $870$ bước mới bớt được một nửa quãng đường.

   Tất cả những điều này đúng cho cái bát áp sát mặt đất tại $(1;\ 1)$, nên với chính mặt đất thì chỉ đúng ở gần nơi ấy.
:::

## Sổ tay của cả chương

| Câu hỏi | Câu trả lời của chương | Khi nào phải dè chừng |
|---|---|---|
| Chỗ cao nhất hay thấp nhất có thể ở đâu? | Nơi tấm ván nằm ngang, nơi không có tấm ván, hoặc trên biên | Ván nằm ngang chưa cho biết đó là nơi như thế nào |
| Đó là nơi như thế nào? | Xem độ cong: $D=ac-b^2>0$ là mũ hoặc bát, $D<0$ là yên | Nếu $D=0$ thì độ cong im lặng |
| Xem bốn hướng có đủ không? | Không, nhưng với dạng toàn phương thì xem một vòng tròn quanh điểm giữa là đủ | Với mặt đất khác, có khi đi thẳng theo mọi hướng cũng chưa đủ |
| Có chắc là có chỗ cao nhất và thấp nhất không? | Có, nếu tập đóng và bị chặn và độ cao không có bước nhảy | Thiếu biên hoặc không bị chặn thì có thể không có |
| Không tấm ván nào chạm mọi cây cọc. Tấm nào tốt nhất? | Tấm thỏa mãn $A^{\mathsf T}A\mathbf u=A^{\mathsf T}\mathbf h$ | Chỉ có một tấm như thế nếu các cột độc lập tuyến tính |
| Không giải phương trình thì đi xuống bằng cách nào? | $\mathbf x-t\,\nabla f(\mathbf x)$, lặp đi lặp lại | Hệ số bước cố định phải dưới $2/\lambda_{\max}$ |
| Khi nào nằm ngang cũng là thấp nhất? | Luôn luôn, nếu mặt đất lồi | Mặt đất ấy có thể chẳng có nơi nào nằm ngang |

::: {.verse}
**Hỏi tấm ván**

| Ván nằm phẳng lặng như tờ,
| Hỏi cao hay thấp, ván lờ như không.
| Đi quanh hỏi mọi độ cong:
| Đều cong lên cả, giữa lòng bát đây.
| Đều cong xuống cả, mũ này.
| Chỗ lên chỗ xuống, yên bày giữa non.
| Nhớ xem rào nữa cho tròn:
| Bên rào dê vẫn đứng còn cao hơn.
:::

## Cánh cửa tiếp theo

Buổi tối, Alice ngồi trên ghế dài với cuốn sổ. Với mỗi nơi trên bản đồ, cô bé đã ghi hai con số, độ dốc về phía đông và độ dốc về phía bắc, và suốt cả chương cô chỉ đi tìm những nơi có hai số $0$. Bây giờ cô lấy tay che cột bên trái, cột ghi các địa điểm, rồi chỉ đọc to hai con số: $225$ và $225$.

Bác giữ nhà gỗ thuộc ngọn núi của mình. Bác hất cằm ngay về phía đông bắc, tới $(0{,}5;\ 0{,}5)$ trên đường lên đỉnh, vì ở đó cả hai độ dốc là $300(1-0{,}5^2)=225$. Cùng lúc ấy Oliver cũng tìm ra, và cậu chắc nịch chỉ về phía ngược lại, tới $(-0{,}5;\ -0{,}5)$ ở bên kia nhà gỗ. Cả hai đều đúng. Trong $1-x^2$ thì $x$ là $0{,}5$ hay $-0{,}5$ cũng như nhau, và $y$ cũng vậy. Thành ra có đến bốn nơi cùng hai con số ấy.

![Hình 3. Bốn nơi trên bản đồ quanh nhà gỗ có cùng hai độ dốc.](figs/04-vi.svg)

Nếu đã biết mình đang ở gần chỗ bác giữ nhà gỗ vừa chỉ thì hai con số là đủ, vì ba nơi kia cách đó một kilômét trở lên. Nhưng Alice tìm ra một nơi mà biết thế cũng không ăn thua. Tại $(0;\ 0{,}5)$, hai độ dốc là $300$ và $225$. Đi từ đó $100$ mét về phía đông thì được $297$ và $225$, đi $100$ mét về phía tây cũng được $297$ và $225$. Hai quãng đi có ngắn đến mấy, miễn là dài bằng nhau, thì vẫn cho cùng hai con số.

Cô gấp cuốn sổ lại, một ngón tay còn kẹp ở giữa. Vừa lúc ấy giáo sư Abel xách xô nước đầy rẽ qua góc nhà, thế là có thể dọn bữa tối. Khi nào thì hai con số dẫn về đúng một nơi, ít ra là ở quanh đó? Và tìm nơi ấy bằng cách nào, nếu không ai biết đảo ngược công thức?
