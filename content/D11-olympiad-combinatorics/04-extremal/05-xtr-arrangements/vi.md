---
title: Móc đỏ, móc xanh
form: 2
quote: "Nút thắt là một sợi dây chưa biết mình muốn đi đường nào."
by: "Bác thủy thủ, hai tay đang bận"
---

Ba chiếc võng sẽ được mắc vào những cái móc trên bức tường phía sau cột buồm. Chiếc thứ tư đã thuộc về Euclid, vì con mèo này chỉ chịu nằm võng khi võng trải dưới sàn. Mọi người mắc thử bằng dây trước, bởi dây có rơi cũng chẳng đau ai.

Bức tường ghép bằng những tấm gỗ vuông, mỗi tấm rộng một bước và cao một bước, tuy rằng ngoài bác thủy thủ thì chưa ai bước lên đó bao giờ. Ba cái móc sơn đỏ mang số $1$, $2$, $3$. Ba cái sơn xanh mang chữ A, B, C. Trong sáu cái móc không có ba cái nào thẳng hàng. Luật thì ngắn. **Mỗi móc đỏ có một sợi dây nối sang một móc xanh, mỗi móc xanh nhận một sợi, và sợi nào cũng căng thẳng.**

Oliver nối theo kiểu không cần nghĩ ngợi: $1$ với A, $2$ với B, $3$ với C.

![Hình 1. Sáu cái móc và cách nối đầu tiên của Oliver. Dây từ 2 và dây từ 3 cắt nhau.](figs/01-vi.svg)

"Kiểu này thế nào cũng có người bị thọc chân vào tai," giáo sư nói.

Vậy không được để hai sợi dây nào cắt nhau. Móc $1$ có ba móc xanh để chọn, đến móc $2$ còn hai, đến móc $3$ còn một. Tất cả có $3\cdot2\cdot1=6$ cách. Trong đó có cách nào không có chỗ cắt nhau không? Bạn hãy chép hình ra giấy và thử xem. Nhưng đừng thử hết cả sáu. Với mười móc mỗi màu sẽ có $10\cdot9\cdot\ldots\cdot1=3\,628\,800$ cách, và ta muốn biết câu trả lời cho cả bức tường ấy nữa, dù các móc đóng ở đâu.

## Bớt một chỗ cắt, thêm một chỗ cắt

Oliver làm như bất cứ ai cũng sẽ làm. Ở chỗ hai sợi dây cắt nhau, cậu cho hai móc đỏ đổi móc xanh cho nhau. Dây từ $2$ và dây từ $3$ cắt nhau, vậy $2$ nối sang C còn $3$ nối sang B. Chỗ cắt này biến mất. Hai dây cũ vốn là hai đường chéo của một hình bốn góc, còn hai dây mới là hai cạnh đối của hình đó.

Nhưng bây giờ dây từ $3$ sang B chạy ngang cả bức tường, và nó cắt dây từ $1$ sang A. Trước có một chỗ cắt, sau vẫn một chỗ cắt. Cậu đổi lần nữa, $1$ nối sang B và $3$ nối sang A, và lần này thì không còn sợi nào cắt sợi nào.

![Hình 2. Hai lần sửa của Oliver. Lần đầu bỏ được một chỗ cắt nhưng lại sinh ra một chỗ khác.](figs/02-vi.svg)

Có phải cậu gặp may không? Ta rất muốn nói rằng mỗi lần sửa thì bớt đi một chỗ cắt, nên sớm muộn cũng hết. Nhưng bức hình ở giữa cho thấy nói thế là sai. Với bốn móc mỗi màu, có khi sửa một chỗ cắt lại thành hai. Ta sẽ gặp một bức tường như vậy trong xưởng của chương. Thế nên số chỗ cắt chẳng chứng minh được gì ở đây. Nó thích giảm lúc nào thì giảm.

## Đoạn dây còn thừa

Alice là người cầm cuộn dây, nên cô để ý thấy một chuyện khác. Lần sửa nào cô cũng được trả lại một đoạn. Cô ghi tổng độ dài của cả sáu cách. Chẳng hạn dây từ $2$ sang A dài $4$ bước, còn dây từ $1$ sang A dài $\sqrt{6^2+1^2}$, tức là vào khoảng $6{,}1$ bước.

| Móc 1, 2, 3 nối sang | Tổng độ dài, tính bằng bước | Số chỗ cắt |
|---|---:|---:|
| A, B, C | 18,2 | 1 |
| A, C, B | 16,3 | 1 |
| B, A, C | 9,4 | 0 |
| B, C, A | 10,4 | 0 |
| C, A, B | 12,9 | 0 |
| C, B, A | 15,8 | 1 |

Hai lần sửa của Oliver đưa tổng từ $18{,}2$ xuống $16{,}3$ rồi xuống $10{,}4$. Có phải lúc nào cũng thế không? Giả sử hai móc đỏ $R$ và $S$ nối sang hai móc xanh $P$ và $Q$, và hai dây cắt nhau tại điểm $X$. Một con kiến bò từ $R$ theo dây đến $X$, ở đó nó rẽ sang dây kia và bò tiếp đến $Q$. Đó là một đường đi từ $R$ đến $Q$ có một chỗ gãy, nên dây căng thẳng từ $R$ đến $Q$ ngắn hơn. Con kiến thứ hai bò từ $S$ đến $X$ rồi đến $P$, và dây thẳng từ $S$ đến $P$ cũng ngắn hơn.

![Hình 3. Hai con kiến bò trên hai dây cắt nhau, và cả hai con gộp lại thì đi qua mỗi đoạn dây đúng một lần. Hai dây nét đứt ngắn hơn.](figs/03-vi.svg)

Gộp lại, hai con kiến đã bò hết hai dây cũ, mỗi đoạn đúng một lần. Vậy tổng hai dây mới ngắn hơn tổng hai dây cũ, mà các dây khác thì không ai đụng tới. **Mỗi lần đổi ở một chỗ cắt, tổng độ dài giảm đi.** Nhưng ở $X$ có gãy thật không? Nếu không gãy thì $Q$ nằm trên đường thẳng qua $R$ và $X$. Móc $P$ cũng nằm trên đường thẳng ấy, thành ra ba móc $R$, $P$, $Q$ thẳng hàng. Trên bức tường này không có ba móc nào như vậy. Với $S$ cũng thế.

## Hỏi cách ngắn nhất

Giờ thì ta không sửa gì nữa. Chỉ có sáu cách, mà trong sáu độ dài thì phải có một độ dài nhỏ nhất. Hãy lấy cách ngắn nhất ấy, chẳng cần hỏi đó là cách nào. Trong cách này có thể có hai dây cắt nhau không? Nếu có, ta đổi chúng và được một cách tốn ít dây hơn. Nhưng không cách nào tốn ít dây hơn cách ngắn nhất. Vậy trong cách ngắn nhất không có chỗ cắt.

Phép chứng minh đến đây là xong, và nhiều hơn sáu cách thì nó vẫn đúng. Với mười móc mỗi màu có $3\,628\,800$ độ dài, và trong số đó vẫn có độ dài nhỏ nhất, vì chúng chỉ có hữu hạn. Nếu hai cách cùng ngắn nhất thì lấy cách nào cũng được. Đây là **nguyên lý cực hạn** dùng cho cách sắp xếp: chọn một đại lượng để đo, lấy cách sắp xếp tốt nhất theo đại lượng ấy, rồi chỉ ra rằng nếu còn lỗi thì có thể làm cho nó tốt hơn nữa.

::: {.verse}
**Đường ngắn nhất**

| Dây căng mấy lối trên tường,
|     Ngắn hơn cả thảy, một đường nằm trong.
| Chưa tìm ra nó cũng xong,
|     Vẫn hay một chuyện: dây không vướng nhau.
|
| Ví như có cắt ở đâu,
|     Đổi đầu, hai sợi dây sau ngắn rồi.
| Ngắn hơn ngắn nhất, than ôi,
|     Đố ai tìm được trên đời, đố ai.
:::

Phép chứng minh này cho biết có một cách như vậy, không cho biết đó là cách nào. Nó cũng không nói rằng chỉ cách ngắn nhất mới được. Trong bảng có ba cách không có chỗ cắt, và cách dài nhất trong ba cách ấy tốn tới $12{,}9$ bước dây.

Oliver hỏi vậy mấy lần sửa của cậu có phí công không. Không phí chút nào. Mỗi lần sửa dây lại ngắn đi, nên không cách nào quay lại lần thứ hai, mà tất cả chỉ có hữu hạn cách. Vậy việc sửa phải dừng, và nó chỉ dừng khi không còn chỗ cắt. Đó chính là ý của Chương 3: có một đại lượng chỉ giảm, không tăng, nên trò chơi nào cũng phải kết thúc. Có điều cậu dừng ở $10{,}4$ bước, trong khi cách ngắn nhất chỉ tốn $9{,}4$. Dừng lại chỉ có nghĩa là không còn lỗi để sửa, chưa chắc đã là tốt nhất.

## Ba cuộn dây và một cái thang

Chỗ dây còn lại được quấn thành ba cuộn nặng $1$, $2$ và $3$ kilôgam. Cạnh cái thang có ba cái chốt, ở độ cao $1$, $2$ và $3$ mét. Mỗi cuộn phải treo vào một chốt riêng, và bác thủy thủ muốn đỡ phải nhấc nhiều. Nhấc $3$ kilôgam lên $2$ mét thì tính là $3\cdot2=6$. Vậy cuộn nào treo ở đâu?

Lại có sáu cách, và lại hỏi cách tốt nhất. Giả sử trong cách ấy có một cuộn nặng treo cao hơn một cuộn nhẹ. Cho hai cuộn đổi chỗ. Khi đó cuộn nặng bớt được một khoảng độ cao, cuộn nhẹ tăng thêm đúng khoảng ấy. Gộp lại thì có lợi, vì cùng một khoảng độ cao, cuộn nặng bớt được nhiều hơn phần cuộn nhẹ tăng lên. Thử với $3$ kilôgam ở $3$ mét và $1$ kilôgam ở $1$ mét. Tổng là $9+1=10$, còn sau khi đổi là $3+3=6$. Vậy trong cách tốt nhất không có cuộn nặng nào treo cao hơn cuộn nhẹ, và như thế chỉ còn đúng một thứ tự. Đây là cả sáu cách.

| Từ chốt thấp nhất lên | Tổng | Đổi chỗ có lợi không? |
|---|---:|---|
| 3, 2, 1 | $3+4+3=10$ | không |
| 2, 3, 1 | $2+6+3=11$ | có, đổi 2 và 3 |
| 3, 1, 2 | $3+2+6=11$ | có, đổi 1 và 2 |
| 2, 1, 3 | $2+2+9=13$ | có, đổi 1 và 3 |
| 1, 3, 2 | $1+6+6=13$ | có, đổi 1 và 3 |
| 1, 2, 3 | $1+4+9=14$ | có, đổi hai cuộn nào cũng lợi |

![Hình 4. Cuộn nặng ở trên cùng và cuộn nhẹ ở dưới cùng đổi chỗ cho nhau. Tổng giảm đi 4.](figs/04-vi.svg)

## Khi đổi mà chẳng được lợi gì

Hai con kiến cần một chỗ gãy thật sự ở $X$. Thử cho hai móc đỏ ở $0$ và $1$ trên một đường thẳng, hai móc xanh ở $2$ và $3$ trên chính đường thẳng ấy. Dây từ $0$ đến $2$ và từ $1$ đến $3$ dài tổng cộng $2+2=4$ bước, còn sau khi đổi là $3+1=4$. Chẳng bớt được gì, và trong cả hai cách các dây đều nằm đè lên nhau. Ở đây chính điều cần chứng minh cũng sai.

![Hình 5. Bốn cái móc trên một đường thẳng. Cả hai cách đều tốn 4 bước dây, và cách nào dây cũng đè lên nhau. Dây được vẽ cong ra chỉ để bạn nhìn rõ từng sợi.](figs/05-vi.svg)

Ta còn cần biết chắc rằng có cách ngắn nhất. Hãy hình dung một bức tường dài vô tận với vô hạn móc của cả hai màu, và dây nào cũng dài ít nhất một bước. Khi ấy cách nào cũng tốn vô hạn dây. Không cách nào có một tổng độ dài để ghi vào bảng, nên cũng chẳng có cách ngắn nhất mà hỏi. Có thể trên một số bức tường như thế vẫn có cách nối không cắt nhau, nhưng phép chứng minh của ta không tìm ra được.

## Con đường đã đi

![Hình 6. Một đại lượng, cách sắp xếp tốt nhất, một lỗi trong đó, rồi một cách lại tốt hơn nữa, vô lý.](figs/06-vi.svg)

Nên nghĩ đến ý này khi đề hỏi có cách sắp xếp tốt hay không, và khi có một phép đổi nhỏ gỡ được lỗi. Khi đó ta đi tìm một đại lượng cứ mỗi lần đổi lại tốt lên. Nó không nhất thiết phải là số lỗi.

Cuối cùng dây được mắc theo cách ngắn nhất, $1$ sang B, $2$ sang A và $3$ sang C. Chẳng ai nghĩ đến chuyện A nằm ngay bên dưới $2$. Thế là một trong ba chiếc võng treo dựng đứng. Từ hôm ấy giáo sư ngủ trong chiếc võng này, và ông bảo như thế đỡ mất công ngồi dậy. Cuộn dây với chỗ dây còn lại được đem sang xưởng, nơi trên tường có tám cái móc và có một lần sửa làm cho mọi thứ rối thêm. Ở đó bạn có tìm được cách ngắn nhất không, và nhờ đâu bạn biết nó ngắn nhất?

## Bí mật toán học

> **Điều cần chứng minh.** Trong mặt phẳng có $n$ điểm đỏ và $n$ điểm xanh, không có ba điểm nào thẳng hàng. Khi đó có thể nối mỗi điểm đỏ với một điểm xanh của riêng nó bằng đoạn thẳng, sao cho không có hai đoạn nào cắt nhau.
>
> **Vì sao.** Chỉ có $n\cdot(n-1)\cdot\ldots\cdot1$ cách nối. Lấy một cách có tổng độ dài nhỏ nhất. Nếu $RP$ và $SQ$ cắt nhau tại $X$ thì
>
> $$RQ+SP<RX+XQ+SX+XP=RP+SQ,$$
>
> và đổi lại sẽ được tổng độ dài nhỏ hơn.
>
> **Hai dãy số.** Nhân mỗi số trong dãy $a_1\le a_2\le\ldots\le a_n$ với một số của dãy $b_1\le b_2\le\ldots\le b_n$, sao cho mỗi số $b$ được dùng đúng một lần, rồi cộng các tích lại. Tổng nhỏ nhất khi số $a$ lớn nhất gặp số $b$ nhỏ nhất, số $a$ lớn thứ hai gặp số $b$ nhỏ thứ hai, và cứ thế tiếp tục.

Cách đọc các ký hiệu: $RP$ là độ dài đoạn thẳng từ $R$ đến $P$. Dấu $<$ là nhỏ hơn hẳn, vì $X$ không nằm trên đường thẳng qua $R$ và $Q$. Ở phần hai dãy số, lấy hai cuộn dây $a<a'$ và hai độ cao $b<b'$. Khi cuộn nặng treo cao, hai tích cộng lại là $ab+a'b'$, còn sau khi đổi là $ab'+a'b$. Tổng giảm đi đúng $(ab+a'b')-(ab'+a'b)=(a'-a)\cdot(b'-b)$, và số này lớn hơn $0$.

## Sổ tay của Alice

| Việc tôi làm | Với những cái móc | Với mấy cuộn dây |
|---|---|---|
| Chọn một đại lượng | Tổng độ dài của dây | Cân nặng nhân độ cao, rồi cộng lại |
| Nói vì sao có cách tốt nhất | Chỉ có hữu hạn cách | Chỉ có hữu hạn cách |
| Tìm lỗi trong cách tốt nhất | Hai dây cắt nhau | Cuộn nặng treo cao hơn |
| Làm cho tốt hơn | Đổi hai móc xanh | Đổi hai cái chốt |
| Kết luận | Cách tốt nhất không có lỗi | Chỉ còn một thứ tự |

## Thử nghĩ xem

1. Trong bảng, cách C, B, A có một chỗ cắt. Hai dây nào cắt nhau, và sửa xong thì được cách nào? Hãy so lại độ dài.
2. Bốn người cùng chờ một vòi nước. Xô của họ cần $1$, $2$, $3$ và $5$ phút để đầy. Xếp theo thứ tự nào thì tổng thời gian chờ nhỏ nhất, và tổng ấy là bao nhiêu? Mỗi người chờ đến khi xô của mình đầy.
3. Cách dài nhất trong mọi cách có bắt buộc phải có chỗ cắt không? Hãy nhìn vào bảng trước, sau đó xét một hình vuông có bốn đỉnh lần lượt là đỏ, xanh, đỏ, xanh.

::: {.answers}
**Lời giải.** 1. Dây từ $1$ sang C cắt dây từ $2$ sang B. Đổi xong thì $1$ sang B, $2$ sang C, $3$ sang A, và tổng độ dài giảm từ $15{,}8$ xuống $10{,}4$. 2. Xô nhanh đầy nhất đi trước: $1$, $2$, $3$, $5$. Thời gian chờ là $1$, $3$, $6$ và $11$, tổng cộng $21$. Xô đầu được tính bốn lần, xô sau ba lần, rồi hai lần, rồi một lần, nên số lần nhiều nhất phải gặp xô nhỏ nhất. 3. Không. Trong bảng, cách dài nhất tốn $18{,}2$ bước và có một chỗ cắt. Nhưng trên hình vuông chỉ có hai cách nối, và mỗi cách gồm hai cạnh đối nhau. Vậy không cách nào có chỗ cắt, và cách dài nhất cũng không. Phép chứng minh của ta xét cách ngắn nhất vì đổi ở một chỗ cắt thì bớt được dây. Nó không nói gì về cách dài nhất.
:::

## Ghi chú lịch sử

**Một đống cát.** Năm 1781, Gaspard Monge hỏi làm thế nào để chuyển một đống cát vào một cái hố sao cho tốn ít công nhất. Với mỗi hạt cát ta phải quyết định nó sẽ đi đâu, và kế hoạch tốt nhất là kế hoạch mà đường đi của mọi hạt cộng lại ngắn nhất. Đó chính là câu hỏi về những cái móc: mỗi hạt cát là một móc đỏ, còn chỗ của nó trong hố là một móc xanh. Năm 2002, Luigi Ambrosio trình bày trước Đại hội Toán học Quốc tế những tiến bộ mới quanh bài toán của Monge. Bản báo cáo ấy cũng dùng đến điều này: trong mặt phẳng, những đường đi thẳng của một kế hoạch tốt nhất không cắt nhau.

*Nguồn: L. Ambrosio, "Optimal Transport Maps in Monge-Kantorovich Problem", Proceedings of the International Congress of Mathematicians 2002, tập III, arXiv:math/0304389, mở ngày 1 tháng 1 năm 2027.*
