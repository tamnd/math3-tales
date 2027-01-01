---
title: Chiếc hộp đồ bỏ quên
form: 2
quote: "Tôi đã thử hết ổ khóa trong nhà này, chẳng ổ nào nhớ ra tôi."
by: "Một chiếc chìa khóa trong hộp đồ bỏ quên"
---

Mỗi năm một lần, bác Corbren dốc ngược chiếc hộp đựng đồ khách bỏ quên. Chưa từng có ai quay lại tìm, trừ một ông khách mất ô, và ông ấy cầm về một chiếc ô tốt hơn.

Lần này trên bàn có một chiếc chìa khóa, nửa cỗ bài, một chiếc găng tay, một xấp vé cũ mặt sau còn trắng, và tám đồng xu, bốn đồng của nước này, bốn đồng của nước khác. Bác Corbren xỏ thử chiếc găng xem sao. Alice nhận cỗ bài. Giáo sư Abel nhận xấp vé, còn muốn có mấy đồng xu thì Oliver phải chui xuống gầm bàn.

"Trong hộp này có thứ gì chơi mãi không dừng không ạ?" Oliver hỏi vọng lên.

Cả nhóm thử cho đến khi đèn cạn dầu. Bạn cũng chỉ cần ngần ấy thứ, và chiếc hộp chẳng giấu gì cả. Riêng lời giải thì nằm ở phía sau, chung chỗ với lời giải các câu đố, để bạn được đoán trước.

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: năm lá bài tìm về chỗ

Bạn cần năm lá bài mang số từ $1$ đến $5$ và một người bạn. Xếp chúng thành hàng theo thứ tự 4, 1, 5, 2, 3. Mỗi nước đi, bạn được chọn hai lá **nằm sát nhau** mà lá lớn hơn ở bên trái, rồi đổi chỗ hai lá ấy. Ngoài ra không được làm gì khác. Khi không còn cặp nào như thế thì hết ván.

![Hình 1. Lúc đầu, và hai nước có thể đi khi ấy. Hàng dưới cùng là lúc hết ván.](figs/01-vi.svg)

Lúc đầu có thể đổi 4 với 1, hoặc đổi 5 với 2. Bạn hãy chơi một mình trước và đếm số nước đi. Sau đó thi với người bạn kia, mỗi người năm lá: một người tìm cách đi thật ít nước, người kia thì la cà, cố đi thật nhiều nước.

*Trước khi chơi, hãy đoán hai người sẽ hơn kém nhau bao nhiêu nước.* Sau đó xếp 5, 4, 3, 2, 1 và đoán xem hàng này mất bao nhiêu nước.

Muốn biết vì sao lại ra kết quả ấy, bạn hãy ghi ra mọi cặp lá bài mà lá lớn nằm ở đâu đó bên trái lá nhỏ, kể cả những cặp nằm xa nhau. Sau mỗi nước đi lại ghi lần nữa.

### Thí nghiệm thứ hai: năm tấm vé xếp vòng tròn

Bạn cần năm mảnh giấy nhỏ làm vé và một cây bút chì có gắn tẩy. Viết lên mỗi tấm vé một số nguyên rồi xếp thành vòng tròn. Trong đó có thể có số âm, nhưng tổng của cả năm số phải lớn hơn $0$. Mỗi nước đi, bạn chọn một tấm vé có số âm $y$. **Xóa dấu trừ của số ấy, tức là $y$ thành $-y$. Rồi cộng số $y$ cũ vào mỗi tấm trong hai tấm vé bên cạnh.** Khi không còn số âm nào thì hết ván.

![Hình 2. Một nước đi. −3 thành 3, và mỗi tấm vé bên cạnh được cộng −3: 2 thành −1, còn 4 thành 1.](figs/02-vi.svg)

Giáo sư viết $2,-3,4,-1,1$ lên mấy tấm vé, và lần nào ông cũng chọn số nhỏ nhất. Bảng dưới đây đọc các tấm vé theo chiều kim đồng hồ, bắt đầu từ tấm trên cùng.

| Nước đi | Vòng số | Số được chọn tiếp | Số dấu trừ | Tổng |
|---:|---|---:|---:|---:|
| 0 | 2, −3, 4, −1, 1 | −3 | 2 | 3 |
| 1 | −1, 3, 1, −1, 1 | số −1 đầu tiên | 2 | 3 |
| 2 | 1, 2, 1, −1, 0 | −1 | 1 | 3 |
| 3 | 1, 2, 0, 1, −1 | −1 | 1 | 3 |
| 4 | 0, 2, 0, 0, 1 | | 0 | 3 |

Hãy nhìn nước 1 và nước 3. Một dấu trừ mất đi, nhưng tấm vé bên cạnh lại mọc ra một dấu trừ mới. Vậy số dấu trừ không phải nước nào cũng giảm, còn tổng thì chẳng nhúc nhích. Oliver từng gặp một vòng phải đi mười tám nước. Vậy có chắc lần nào cũng hết ván không?

*Và người khéo chơi có tiết kiệm được nước nào không?* Giáo sư cũng có thể bắt đầu từ số $-1$ kia mà. Bạn hãy chơi lại vòng này theo thứ tự khác, rồi lấy vòng $1,1,-5,3,1$ và thử hai thứ tự. Nếu đọc trên màn hình thì bạn chỉ việc bấm vào các tấm vé.

::: {.play #five-slips}
![Hình 3. Ván chơi của giáo sư, từ vòng đầu đến vòng cuối. Tấm vé đóng khung là tấm sắp được chọn.](figs/03-vi.svg)

Trên giấy: vòng $2,-3,4,-1,1$ có đúng ba cách chơi đến hết ván. Có thể chọn lần lượt $-3,-1,-1,-1$ như trong bảng, hoặc bắt đầu từ số $-1$ ở tấm vé thứ tư, hoặc để dành tấm ấy đến nước thứ hai. Hãy chơi hai cách còn lại, rồi ghi số nước đi và vòng cuối cùng.
:::

Ai thích đi săn thì hãy tìm một con số tính cho cả vòng mà nước nào cũng giảm. Gợi ý: với mỗi tấm vé, lấy hiệu của hai số ở hai bên.

### Thí nghiệm thứ ba: chiếc máy tám đồng xu

Tám đồng xu đủ để làm một chiếc máy lớn hơn. Lấy bốn đồng loại này (V), bốn đồng loại kia (B), và một que diêm làm ngón tay. Xếp các đồng xu thành hàng rồi đặt que diêm dưới một đồng. Mỗi lần kéo, cả khối đồng cùng loại chứa đồng ở chỗ que diêm chuyển sang đầu bên trái, còn que diêm giữ nguyên chỗ. Khi chỉ còn hai khối thì máy mở.

Que diêm có thể nằm ở bất cứ vị trí nào trong tám vị trí. Với một số vị trí, cả $70$ hàng xu đều làm máy mở. Với những vị trí khác thì có hàng xu đóng mãi.

*Những vị trí nào là tốt?* Bạn hãy đoán trước. Sau đó, với mỗi vị trí không tốt, hãy tìm một hàng xu đóng mãi.

::: {.play #eight-coins}
![Hình 4. Chiếc máy tám đồng xu. Ngón tay ở vị trí thứ bảy, hàng xu có năm khối. Máy có mở không?](figs/04-vi.svg)

Trên giấy: với mỗi vị trí từ 1 đến 8, hãy hỏi ba câu. Khối đầu phải có bao nhiêu đồng thì ngón tay mới chỉ vào nó? Khối cuối phải có bao nhiêu đồng? Và bốn khối cỡ ấy có vừa trong tám đồng xu không?
:::

## Câu đố

1. Ba mươi khách ngồi ở hai dãy bàn dài. Mỗi người có nhiều nhất ba kẻ thù trong số những người kia, và người này là kẻ thù của người kia thì người kia cũng là kẻ thù của người này. Có xếp chỗ được để mỗi người có nhiều nhất một kẻ thù ở dãy bàn mình không?
2. Trong trò năm lá bài, bây giờ được đổi chỗ hai lá bất kỳ miễn là lá lớn nằm bên trái lá nhỏ, kể cả khi giữa chúng còn lá khác. Có chắc vẫn hết ván không? Từ 5, 4, 3, 2, 1 thì ít nhất và nhiều nhất là bao nhiêu nước?
3. Ba chiếc cốc đứng thành hàng, trong cốc trái có một hạt đậu. Lấy một hạt khỏi cốc trái thì bỏ ba hạt vào cốc giữa. Lấy một hạt khỏi cốc giữa thì bỏ ba hạt vào cốc phải. Hạt lấy từ cốc phải thì cất vào túi. Sau bao nhiêu nước thì cả ba cốc đều cạn?
4. Hai chiếc cốc đứng cạnh nhau, trong cốc có mấy hạt đậu. Trong ba trò sau, trò nào chắc chắn phải dừng, người chơi có đi thế nào cũng vậy? (a) Lấy một hạt ở cốc trái và bỏ ba hạt vào cốc phải, hoặc lấy một hạt ở cốc phải. (b) Lấy một hạt ở cốc trái và bỏ hai hạt vào cốc phải, hoặc lấy một hạt ở cốc phải và bỏ một hạt vào cốc trái. (c) Lấy hai hạt ở một cốc và bỏ một hạt vào cốc kia.
5. Bác Corbren muốn luộc một quả trứng bảy phút bằng năm đồng xu. Mỗi phút bác đếm số đồng ngửa, giả sử là $k$, rồi lật đồng ở vị trí $k$. Hãy tìm mọi hàng xu mất đúng bảy phút. (Đồng hồ chỉ $2P-k^2$, với $P$ là tổng các vị trí có đồng ngửa.)
6. Bây giờ chiếc máy có năm đồng vàng và năm đồng bạc. Hãy chứng tỏ hàng xu nào cũng làm máy mở nếu ngón tay ở vị trí thứ tám, và tìm một hàng xu đóng mãi nếu ngón tay ở vị trí thứ chín.
7. Trên tờ giấy có ba số: $0$, $0$, $1$. Mỗi nước đi, chọn hai số khác nhau, tính trung bình cộng của chúng rồi viết số ấy hai lần, thay vào chỗ của từng số. Như vậy trên giấy lúc nào cũng có ba số. Hãy chứng tỏ tổng ba bình phương giảm sau mỗi nước. Tổng ấy không bao giờ xuống dưới $0$. Vậy trò này có dừng không?

::: {.answers}
**Lời giải.**

*Những lá bài.* Hai người về đích cùng lúc, ai cũng mất năm nước. Lúc đầu có năm cặp sai thứ tự: 4 và 1, 4 và 2, 4 và 3, 5 và 2, 5 và 3. Khi hai lá sát nhau đổi chỗ thì chỉ cặp ấy đổi thứ tự, vì mọi lá khác vẫn nằm cùng một phía của cả hai như trước. Vậy mỗi nước sửa đúng một cặp, và số cặp sai thứ tự là một chiếc đồng hồ. Ở hàng 5, 4, 3, 2, 1 thì cả mười cặp đều sai, nên mất mười nước. Hầu như nước nào cũng được chọn, mà chọn thế nào cũng vậy.

*Những tấm vé.* Chơi theo thứ tự nào cũng hết ván sau bốn nước, với vòng $0,2,0,0,1$. Từ vòng $1,1,-5,3,1$ thì luôn là mười tám nước. Thứ tự không ảnh hưởng đến kết quả, nhưng trang này không chứng minh điều đó: một máy tính đã thử hết $27549$ vòng gồm các số từ $-4$ đến $4$ có tổng dương. Lý do cho mọi vòng là một định lý của K. Eriksson năm 1996, nguồn ghi ở dưới các lời giải.

Còn việc ván nào cũng phải hết thì chứng minh được ngay ở đây. Với mỗi tấm vé, lấy hiệu của hai số ở hai bên, bình phương lên, rồi cộng cả năm bình phương lại. Trong ván chơi của giáo sư, con số $f$ này lần lượt là $42,24,18,12,6$. Bây giờ lấy một vòng bất kỳ. Gọi $y$ là số được chọn, bốn số kia đặt tên như trong Hình 5, và gọi $S$ là tổng của cả năm số.

![Hình 5. Vòng vé trước và sau một nước đi. Chỉ có y và hai số bên cạnh thay đổi.](figs/05-vi.svg)

Bình phương ở tấm vé $y$ giữ nguyên, vì hai số bên cạnh là $x$ và $z$ cùng thay đổi một lượng như nhau. Các bình phương kia thay đổi như trong bảng. Chẳng hạn hai bên tấm vé $x$ là $u$ và $y$, mà $y$ thì thành $-y$.

| Tấm vé | Bình phương lúc trước | và lúc sau | Thay đổi |
|---|---|---|---|
| $x$ | $(y-u)^2$ | $(-y-u)^2$ | $4uy$ |
| $z$ | $(y-w)^2$ | $(-y-w)^2$ | $4wy$ |
| $u$ | $(x-w)^2$ | $(x+y-w)^2$ | $2y(x-w)+y^2$ |
| $w$ | $(z-u)^2$ | $(z+y-u)^2$ | $2y(z-u)+y^2$ |

Cộng lại được $2y(u+w+x+z+y)=2yS$. Ở nước đầu tiên của giáo sư, $y=-3$ và $S=3$, nên $f$ thay đổi $2\cdot(-3)\cdot3=-18$, từ $42$ xuống $24$. Nói chung, $y$ lớn nhất là $-1$, còn $S$ nhỏ nhất là $1$, nên mỗi nước $f$ giảm ít nhất $2$. $f$ là số nguyên và không bao giờ xuống dưới $0$. Vậy ván nào cũng phải hết.

Bây giờ bạn hãy nhìn lại mấy lá bài. Ghi hiệu từ mỗi lá đến lá kế tiếp: $4,1,5,2,3$ cho ta $-3,4,-3,1$. Nếu 4 và 1 đổi chỗ thì các hiệu là $3,1,-3,1$. Số $-3$ mất dấu trừ, còn số $4$ bên cạnh được cộng thêm $-3$. Đó chính là trò chơi với những tấm vé, chỉ khác là xếp thành hàng thay vì thành vòng.

*Tám đồng xu.* Chiếc máy trong Hình 4 mở sau ba lần kéo: BBBVBVVV, VVVBBBVB, VVVVBBBB. Nhưng vị trí thứ bảy không tốt cho mọi hàng xu. Những vị trí tốt là 4, 5 và 6.

| Ngón tay ở vị trí | 1 | 2 | 3 | 4, 5 hoặc 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|
| Số hàng làm máy mở, trong 70 hàng | 2 | 6 | 20 | 70 | 64 | 8 |

Với vị trí 1, 2 và 3, hãy xếp số đồng vàng đúng bằng số vị trí, rồi cả bốn đồng bạc, rồi những đồng vàng còn lại, chẳng hạn VVVBBBBV. Khi đó khối đầu nằm dưới ngón tay và mãi mãi chẳng có gì thay đổi. Với vị trí 7 và 8, hãy lấy VVBBVVBB: khối cuối cứ lên đầu mãi. Ở vị trí 4, 5 và 6, khối đầu phải có bốn đồng, tức là đủ cả loại ấy. Nếu khối cuối cứ lên đầu mãi thì có bốn khối, mỗi khối ít nhất $3$ đồng, tổng cộng $12$ đồng, mà chỉ có tám.

*Các câu đố.*

1. Được. Cứ xếp đại đi. Nếu ai có hai hoặc ba kẻ thù ở dãy bàn mình thì người ấy sang dãy kia. Ở đó người ấy có nhiều nhất một kẻ thù, vì cả thảy không quá ba. Vậy số cặp kẻ thù ngồi cùng dãy giảm ít nhất $1$. Đó là số nguyên, nên đến một lúc không ai còn phải đứng dậy nữa, và khi ấy mỗi người có nhiều nhất một kẻ thù ở dãy bàn mình.
2. Chắc chắn hết ván. Giả sử lá lớn $a$ đổi chỗ với lá nhỏ $b$. Cặp này được sửa. Một lá ở giữa mà lớn hơn cả hai hoặc nhỏ hơn cả hai thì trước có một cặp sai, sau cũng có một cặp sai. Một lá ở giữa mà số nằm giữa $b$ và $a$ thì trước có hai cặp sai, sau không có cặp nào. Vậy số cặp sai giảm ít nhất $1$. Do đó có nhiều nhất mười nước, và chỉ đổi những lá sát nhau thì đạt được đúng mười. Ít nhất là hai nước: đổi 5 với 1, rồi 4 với 2. Một nước thì không đủ, vì có bốn lá nằm sai chỗ mà mỗi nước chỉ đụng đến hai lá.
3. $13$ nước, theo thứ tự nào cũng vậy. Cho mỗi hạt ở cốc phải trọng lượng $1$, mỗi hạt ở cốc giữa $1+3\cdot1=4$, mỗi hạt ở cốc trái $1+3\cdot4=13$. Cả ba loại nước đi đều làm tổng trọng lượng giảm đúng $1$. Trong truyện "Chiếc túi càng lấy càng đầy" thì không làm thế được, vì ở đó số quả bóng mới không có giới hạn nào.
4. (a) chắc chắn dừng: so sánh bộ số (trái, phải) theo thứ tự từ điển, hoặc cho mỗi hạt bên trái trọng lượng $4$, mỗi hạt bên phải trọng lượng $1$. (b) không bao giờ dừng, miễn là lúc đầu có ít nhất một hạt: tổng số hạt không bao giờ giảm, nên lúc nào cũng còn nước để đi. (c) chắc chắn dừng, vì mỗi nước tổng số hạt giảm $1$.
5. Có ba hàng: SSSNS, NNSSN và NSNNS. Từ $2P-k^2=7$ suy ra $k$ lẻ. Với $k=1$ thì cần $P=4$. Với $k=3$ thì cần $P=8$, tức là $1+2+5$ hoặc $1+3+4$. Với $k=5$ thì tổng là $15$, và đồng hồ chỉ $5$.
6. Ở vị trí thứ tám, khối đầu không thể nằm dưới ngón tay, vì như thế phải có tám đồng. Khối cuối mà nằm dưới ngón tay thì có ít nhất ba đồng. Nếu số khối đứng yên mãi ở mức trên hai thì có ít nhất bốn khối, mỗi khối từ ba đồng trở lên. Trong đó có hai khối vàng, nên phải có sáu đồng vàng. Nhưng chỉ có năm. Ở vị trí thứ chín, khối cuối chỉ cần hai đồng, và hàng VVVBBBVVBB đóng mãi.
7. Thay $a$ và $b$ bằng $m=\frac{a+b}2$ thì phần tổng bình phương của chúng đổi từ $a^2+b^2$ thành $2m^2$, tức là giảm $\frac{(a-b)^2}2$. Nhưng trò này không dừng. Lúc đầu có hai số bằng nhau và số thứ ba khác chúng. Vậy phải chọn số thứ ba và một trong hai số bằng nhau. Trung bình của chúng khác với số còn lại, nên lại có hai số bằng nhau và một số khác. Ba số lần lượt là $0,0,1$, rồi $0,\frac12,\frac12$, rồi $\frac14,\frac14,\frac12$, cứ thế mãi mãi. Tổng bình phương giảm theo những bước ngày càng nhỏ.

*Nguồn cho trò tấm vé: Robert G. Donnelly, The numbers game, geometric representations of Coxeter groups, and Dynkin diagram classification results, 2006, arxiv.org/abs/math/0610702, Định lý 2.1. Ở đó các dấu được viết ngược lại. Câu hỏi trò chơi có phải dừng không là Bài 3 của kỳ thi Olympic Toán học Quốc tế năm 1986.*
:::

## Sổ tay của cả chương

Khi đồ đạc đã về hết trong hộp, Alice bày những trang ghi của sáu truyện cạnh nhau và chép gọn thành một trang.

| Truyện | Thứ chỉ đi một chiều | Mỗi nước đi bao xa | Vì sao phải dừng | Cẩn thận |
|---|---|---|---|---|
| Tấm lật | Tổng của cả bảng | tăng ít nhất 2 | Có trần | Lúc dừng, tổng chưa chắc đã lớn nhất |
| Viên bi | Số cặp cùng bát | giảm ít nhất 1 | Số nguyên, không dưới 0 | Mỗi lúc chỉ một viên nhảy |
| Chiếc chốt | Trọng lượng của mọi chốt | không bao giờ tăng | Ở đây không nói về lúc dừng, mà nói hàng 5 quá xa | Trọng lượng không cấm thì vẫn phải chỉ ra các cú nhảy |
| Chiếc túi | Bộ ba số lượng: quả 3, quả 2, quả 1 | nhích về phía đầu từ điển | Bộ số có độ dài cố định | Lúc đầu không có giới hạn nào cho số nước |
| Đồng xu luộc trứng | $2P-k^2$ | giảm đúng 1 | Chỉ bằng 0 khi đã kết thúc | Không phải trò nào cũng có đồng hồ như thế |
| Đồng xu trong máy | Số khối | giảm hoặc đứng yên | Tìm xem có thể đứng yên ở đâu | Có khi đứng yên mãi |

Dòng nào cũng kèm theo ba câu hỏi. Có phải với **mọi** loại nước đi, con số chỉ đi theo một chiều không, và có lúc nào đứng yên không? Vì sao trò chơi không thể kéo dài mãi? Và con số nói gì về lúc kết thúc?

::: {.verse}
**Hỏi con số**

| Vật này nhảy, vật kia lăn,
| Hỏi bao giờ sẽ nghỉ chân, chịu thôi.
| Tìm ra số xuống dần rồi,
| Mỗi lần mấy bậc, tới nơi sàn nào?
| Nếu còn nằm nghỉ trên cao,
| Đếm xem có thật chỗ nào đứng yên.
:::

## Cánh cửa tiếp theo

Bác Corbren cất chiếc hộp lên giá. Trên đó vẫn còn hai chiếc bát với bảy viên bi từ tối hôm nọ, và trong bát mọi thứ đều yên. Tối hôm ấy phải mất năm cú nhảy.

Alice ngắm hai chiếc bát một lúc. Chỉ có $2^7=128$ cách chia bảy viên bi vào hai bát, và với mỗi cách thì có một số cặp đẩy nhau nằm cùng bát. Trong $128$ con số ấy phải có một số nhỏ nhất. Giả sử bác Corbren bắt đầu ngay bằng cách chia ấy. Khi đó viên nào còn đòi nhảy được?

![Hình 6. Bên trái là cách làm của căn phòng này, từng cú nhảy một, xuống đến 2. Bên phải mỗi chấm là một trong 128 cách chia. Bốn chấm màu cam có số nhỏ nhất, là 2.](figs/06-vi.svg)

Giáo sư đã mặc áo khoác. Ông lại cởi ra. Lần nào cả nhóm cũng đợi cho đến khi không còn gì nhỏ đi được nữa. Liệu có thể chọn ngay cái nhỏ nhất từ đầu không?
