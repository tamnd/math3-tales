---
title: Một buổi tối ở nhà đèn
form: 2
quote: "Ai thắp đèn số 0 thì rửa bát. Ai không thắp thì cũng rửa bát."
by: "Nội quy nhà bếp của nhà đèn"
---

Buổi tối cuối cùng, ông giữ đèn không có việc gì để làm. Ba mươi năm nay ông chưa gặp cảnh ấy bao giờ, và ông thấy khổ sở lắm. Ông đếm que diêm. Rồi ông ngồi lau vỏ hộp diêm.

Thế là Alice dọn bàn bếp, Oliver đi lấy đĩa và đồng xu, còn Euclid nằm xuống chính giữa bàn, đúng chỗ vướng cho cả ba thí nghiệm. Bạn cũng làm được đấy. Bạn cần năm đồng xu to nhỏ khác nhau, ba cái đĩa, ít giấy kẻ ô và một cây bút chì.

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: ngọn tháp trên đĩa

Bày ba cái đĩa thành một hàng, rồi xếp năm đồng xu chồng lên nhau ở đĩa bên trái, đồng lớn nhất nằm dưới cùng. Phải đưa cả chồng sang đĩa bên phải. Mỗi lần chỉ được chuyển một đồng, và không đồng nào được nằm trên một đồng nhỏ hơn. Đó là việc của những cái chụp đèn ở mục 7.5, chỉ khác là không sợ vỡ.

*Hãy bắt đầu với một đồng, rồi hai, rồi ba. Trước mỗi lần, bạn thử đoán xem ngọn tháp tiếp theo cần bao nhiêu lần chuyển, rồi ghi số tìm được vào bảng.*

| Số đồng xu | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---:|---:|---:|---:|---:|
| Ít nhất mấy lần chuyển | $1$ | ? | ? | ? | ? |

![Hình 1. Ba đồng xu trên đường đi. Trên cùng là lúc đầu, ở dưới là sau ba lần chuyển và lúc xong, sau bảy lần.](figs/01-vi.svg)

Các số ấy, cũng như mọi lời giải cho ba thí nghiệm, nằm ở cuối mục Câu đố. Bạn mà hết nhiều lần hơn thì cũng không sai, chỉ là đi dạo thêm một vòng. Còn ít hơn thì không thể. Trước khi đồng lớn nhất đi được, bốn đồng kia phải nằm cả trên một đĩa, và sau lần đi cuối của đồng lớn nhất, cả bốn lại phải leo lên trên. Vậy là hai lần công việc của bốn đồng, thêm một lần chuyển.

Bây giờ hãy ghi lại lần nào thì đồng nào đi, đồng nhỏ nhất là số $1$. Với bốn đồng thì được dãy

$$1,2,1,3,1,2,1,4,1,2,1,3,1,2,1.$$

Cứ cách một chỗ lại gặp đồng nhỏ nhất. Ở giữa là đồng lớn nhất, và hai bên đều là dãy của ba đồng. Đó chính là tờ số $4$: tờ số $3$, đồng lớn nhất, tờ số $3$. Còn giữa hai lần đi của đồng nhỏ nhất thì chẳng phải chọn gì: ngoài đồng ấy ra chỉ còn đúng một nước đi được phép. Vậy có thể làm xong việc mà không cần tờ giấy nào, miễn là biết đồng nhỏ nhất đi về đâu. *Hãy để mắt đến đồng ấy. Nó luôn chạy theo một chiều qua ba cái đĩa, đến đĩa cuối thì vòng về đĩa đầu. Với năm đồng thì lúc đầu phải đi theo chiều nào, và với bốn đồng thì theo chiều nào?*

### Thí nghiệm thứ hai: những cánh tay vươn xa hơn

Thí nghiệm này là của ông giữ đèn. Ông đã uốn lại các cánh tay đồng, và bây giờ đèn nào cũng thắp ngọn đèn ở cao hơn ba bậc. Trên giấy, bạn vẽ một hàng hai mươi bậc, từ $0$ đến $19$, và đặt một đồng xu lên mỗi bậc có đèn cháy.

*Cần ít nhất bao nhiêu que diêm để đèn nào cũng cháy? Và nếu bạn không thắp những ngọn đầu tiên mà thắp những ngọn khác thì sao?*

::: {.play #lamp-arms}
![Hình 2. Hai mươi ngọn đèn. Cánh tay nào cũng vươn xa ba bậc, và có que diêm ở các đèn 0, 4 và 8. Ba ngọn vẫn tối.](figs/02-vi.svg)

Trên giấy: đánh dấu chéo vào mỗi đèn được thắp bằng diêm, rồi từ đó đi lên, mỗi bước ba bậc. Hãy thử với diêm ở $0$, $4$ và $8$ như trong hình, rồi ở $0$, $3$ và $6$, rồi ở $0$, $1$ và $2$, và sau cùng thử chỉ với hai que diêm.
:::

Thử xong rồi hãy đọc tiếp. Những bước ba bậc chia cầu thang thành ba vệt đèn: $0,3,6,\dots$, rồi $1,4,7,\dots$, rồi $2,5,8,\dots$ Không cánh tay nào vươn từ vệt này sang vệt kia. Vì thế mỗi vệt cần một que diêm riêng, và cháy từ chỗ que diêm ấy trở lên. Đó là lý do cánh tay ba bậc cần ba que diêm, còn ở mục 7.3 thì con tem bốn xu cần bốn que.

| Cánh tay vươn xa | Ít nhất mấy que diêm | Phải thắp ở đâu để đèn nào cũng cháy |
|---:|---:|---|
| $1$ | $1$ | đèn số $0$ |
| $2$ | $2$ | đèn số $0$ và $1$ |
| $3$ | $3$ | đèn số $0$, $1$ và $2$ |
| $4$ | $4$ | đèn số $0$, $1$, $2$ và $3$ |

Điều này có ích khi bạn chứng minh bằng một bước nhìn lại phía dưới. Hãy hỏi bước ấy nhìn lại bao xa, rồi kiểm tra chừng ấy trường hợp lúc đầu.

### Thí nghiệm thứ ba: cái sàn thiếu một ô

Hãy vẽ một cái sàn tám nhân tám ô. Đặt một cái cúc áo lên một ô tùy ý, làm cột đèn. Rồi cắt $21$ viên gạch chữ L bằng giấy, mỗi viên ba ô. Chúng phải phủ kín phần còn lại, như ở mục 7.2.

Đừng bắt đầu từ mép sàn. Hãy bắt đầu ở giữa, bằng một viên gạch đặt quanh tâm, tức là điểm mà bốn phần tư của cái sàn gặp nhau. Viên gạch ấy lấy một ô ở ba phần và chừa phần còn lại ra. *Phải chừa phần nào? Nếu chừa phần khác thì hỏng ở chỗ nào?*

::: {.play #missing-tile}
![Hình 3. Cái sàn với cột đèn. Viên gạch đầu tiên phủ ba trong bốn ô có dấu hỏi.](figs/03-vi.svg)

Trên giấy: đặt viên gạch đầu tiên, lần đầu cho nó chừa một phần, lần sau cho nó chừa phần khác. Mỗi lần hãy đếm xem trong từng phần còn bao nhiêu ô phải phủ, rồi chia cho $3$.
:::

Khi viên đầu tiên đã nằm đúng chỗ, bạn làm y như vậy trong mỗi phần bốn nhân bốn: lại một viên gạch quanh tâm, chừa ra góc đã thiếu một ô. Cuối cùng chỉ còn những mảnh hai nhân hai, mỗi mảnh thiếu một ô, mà mảnh như thế thì chính là một viên gạch chữ L. Tất cả là $1+4+16=21$ viên.

Oliver đặt cái cúc áo lên mười một ô khác nhau, và lần nào cũng xong. Rồi cậu bảo rằng thử như thế là đủ rồi. Alice nhìn cậu cho đến khi chính cậu bật cười. Cái sàn này có $64$ ô, nhưng những cái sàn khác thì nhiều vô tận, và lo cho chúng là việc của cánh tay đồng.

## Câu đố

1. Hãy cộng các lập phương: $1$, rồi $1+8$, rồi $1+8+27$, rồi $1+8+27+64$. Được những số nào? So chúng với $1,3,6,10$. Hãy đoán một công thức rồi chứng minh bằng quy nạp.
2. Oliver chứng minh rằng $6\cdot n=0$ với mọi số tự nhiên $n$. "Với $n=0$ thì đúng. Giả sử đã đúng cho mọi số đến $n$. Viết $n+1=a+b$ với hai số nhỏ hơn. Khi đó $6(n+1)=6a+6b=0+0=0$." Chứng minh này gãy ở số nào?
3. Trong một ngăn kéo khác có tem bốn xu và tem bảy xu. Không thể trả $17$ xu bằng những con tem ấy. Hãy chứng tỏ rằng từ $18$ xu trở lên thì số tiền nào cũng trả được. Bạn cần mấy que diêm?
4. Lấy các số $1,1,2,3,5,8$ và ghép những hình vuông có cạnh như thế, theo Hình 4. Tổng $1+1+4+9+25+64$ bằng bao nhiêu? Ghép tiếp nữa thì được gì?
5. Một lối đi rộng hai ô, dài mười ô. Bạn lát lối ấy bằng những quân đô-mi-nô, mỗi quân phủ hai ô. Có bao nhiêu cách lát? Hãy hỏi đoạn cuối của lối đi được lát như thế nào.
6. Tính $(x+2)^4$ bằng hàng số $4$ của tam giác.
7. Nhân ba số liền nhau, chẳng hạn $4\cdot5\cdot6=120$. Vì sao tích ấy lúc nào cũng chia hết cho $6$? Lời giải nằm ở mục 7.6.
8. Một triệu hạt cát chất lại thì là một đống cát. Bớt một hạt khỏi một đống cát thì vẫn còn một đống cát. Vậy một hạt cũng là một đống, và không có hạt nào cũng là một đống. Ở đây sai chỗ nào?

![Hình 4. Các hình vuông cạnh 1, 1, 2, 3, 5 và 8 ghép thành một hình chữ nhật.](figs/04-vi.svg)

::: {.answers}
**Lời giải.**

1. $1,9,36,100$. Đó là bình phương của $1,3,6,10$, nên ta đoán $1^3+2^3+\dots+n^3=\bigl(\frac{n(n+1)}2\bigr)^2$. Với $n=1$, hai vế đều là $1$. Trong bước quy nạp, ta cộng $(k+1)^3$ vào $\frac{k^2(k+1)^2}4$. Viết với mẫu số $4$ thì lập phương mới là $\frac{4(k+1)(k+1)^2}4$. Bây giờ cả hai số hạng đều có $(k+1)^2$, ta đặt nó ra ngoài: $\frac{(k+1)^2}4\,(k^2+4(k+1))$. Dấu ngoặc cuối là $k^2+4k+4=(k+2)^2$. Đó đúng là công thức cho $k+1$.
2. Ở số $1$. Không thể viết $1$ thành tổng của hai số tự nhiên nhỏ hơn, vì từ $0$ và $0$ chỉ được $0$. Thiếu mất bước từ $0$ sang $1$, và đèn số $1$ không cháy. Giá mà $6\cdot1$ bằng $0$ thì mọi chuyện về sau đều đúng.
3. Thêm một con tem bốn xu thì đi từ $n$ đến $n+4$. Vậy cần bốn que diêm liền nhau: $18=4+7+7$, $19=4+4+4+7$, $20=4+4+4+4+4$, $21=7+7+7$.
4. $104=8\cdot13$, vì hình chữ nhật cao $8$ và rộng $13$. Hình vuông tiếp theo có cạnh $13$, đặt dọc theo cạnh dài. Khi ấy hình chữ nhật là $13$ nhân $21$. Gọi các cạnh là $F_1=1$, $F_2=1$, $F_3=2$, cứ thế, số nào cũng là tổng của hai số trước. Tổng quát, $F_1^2+F_2^2+\dots+F_n^2=F_n\cdot F_{n+1}$, và bước quy nạp chính là hình vuông mới ấy: $F_nF_{n+1}+F_{n+1}^2=F_{n+1}(F_n+F_{n+1})=F_{n+1}F_{n+2}$.
5. Ở cuối lối đi, hoặc có một quân nằm ngang, hoặc có hai quân nằm dọc cạnh nhau. Vậy số cách cho độ dài $n$ bằng số cách cho $n-1$ cộng số cách cho $n-2$, với $1$ cách cho độ dài $0$ và $1$ cách cho độ dài $1$. Đó là ông giữ đèn leo cầu thang ở mục 7.5, và có $89$ cách.
6. $x^4+4x^3\cdot2+6x^2\cdot4+4x\cdot8+16=x^4+8x^3+24x^2+32x+16$. Với $x=1$ ta được $81=3^4$.
7. Chọn ba thứ trong $n+2$ thứ thì có $\frac{(n+2)(n+1)n}6$ cách, mà số cách chọn thì phải là số tự nhiên. Với $4\cdot5\cdot6$ thì có $20$ cách chọn ba trong sáu.
8. Đây là một phép quy nạp đi xuống. Mảnh giấy thứ nhất là "một triệu hạt là một đống", mảnh thứ hai là "bớt một hạt thì vẫn là một đống". Lỗi nằm ở mảnh thứ hai. Nó phải đúng với mọi số hạt, mà chữ "đống" lại không cho biết bao nhiêu hạt thì mới là đống, nên chẳng ai kiểm tra được. Quy nạp cần một điều hoặc đúng hoặc sai với từng số.

**Ba thí nghiệm.** *Ngọn tháp* cần $1$, $3$, $7$, $15$ và $31$ lần chuyển.

*Đồng xu nhỏ nhất.* Nếu số đồng xu là số lẻ thì đồng nhỏ nhất đi thẳng đến đĩa đích, rồi cứ theo chiều ấy mà đi. Nếu là số chẵn thì nó sang đĩa giữa trước.

![Hình 5. Ba cái đĩa xếp thành vòng, và đường đi của đồng xu nhỏ nhất.](figs/05-vi.svg)

Lý do nằm trong các tờ giấy. Chỉ có một đồng thì nó đi thẳng từ đĩa trái sang đĩa phải, đó là một mũi tên ở vòng bên trái trong hình. Tờ số $2$ gọi tờ số $1$ hai lần, một lần từ đĩa trái sang đĩa giữa, một lần từ đĩa giữa sang đĩa phải. Đó là hai mũi tên của vòng kia, nên với hai đồng thì đồng nhỏ nhất chạy theo chiều ngược lại. Tờ số $3$ lại gọi tờ số $2$ cho đúng hai chặng ấy, và chiều đi đổi thêm lần nữa. Cứ thêm một đồng thì lại như vậy.

*Những cánh tay.* Ba que diêm là đủ, đặt ở $0$, $1$ và $2$. Có diêm ở $0$, $4$ và $8$ thì các đèn $1$, $2$ và $5$ vẫn tối, còn từ đèn số $6$ trở đi đều cháy. Có diêm ở $0$, $3$ và $6$ thì mãi mãi cứ ba đèn chỉ có một đèn cháy. Hai que diêm thì không bao giờ đủ.

*Viên gạch đầu tiên* chừa ra phần có cột đèn. Khi ấy phần nào cũng thiếu đúng một ô, còn $15$ ô phải phủ, tức là mỗi phần năm viên. Nếu viên gạch chừa một phần khác thì phần ấy còn nguyên $16$ ô, trong khi phần có cột đèn chỉ còn $14$ ô. Cả $16$ lẫn $14$ đều không chia hết cho $3$.
:::

## Sổ tay của cả chương

Đã khuya mà chẳng ai muốn về trước. Alice chép cả bảy câu chuyện vào một trang, và ông giữ đèn cầm đèn soi cho cô, dù trong bếp đang cháy bốn ngọn khác.

| Mục | Điều cần nhớ | Hình ảnh để nhớ | Hãy cẩn thận |
|---|---|---|---|
| 7.1 | Một ngọn đèn đầu và một cánh tay là đủ cho mọi số tự nhiên | Que diêm và cánh tay đồng | Thiếu que diêm thì tất cả vẫn tối |
| 7.2 | Trong bước quy nạp chỉ thêm phần mới | Thêm một cột, một viên gạch quanh tâm | Bước phải đúng với mọi $k$, kể cả số nhỏ nhất |
| 7.3 | Bước quy nạp được dùng mọi trường hợp trước | Tem bốn xu, bốn que diêm | Bước nhìn lại bao xa thì cần bấy nhiêu chỗ bắt đầu |
| 7.4 | Tập hợp số tự nhiên không rỗng nào cũng có số nhỏ nhất | Ngọn đèn thấp nhất không bao giờ cháy | Với phân số thì có khi không có số nhỏ nhất |
| 7.5 | Quy tắc được tự gọi tên mình, nếu đi xuống đến đáy | Tờ số $8$ hỏi tờ số $7$ | Phải nhìn xuống, và nhìn đủ xa |
| 7.6 | Mỗi số trong tam giác là tổng của hai số ở trên | Lần rẽ cuối cùng của con mèo | $(a+b)^2$ không phải là $a^2+b^2$ |
| 7.7 | Người thư ký xét hai mảnh giấy chứ không xét nghìn ngọn đèn | Con dấu ở ô cửa | Tự mình đọc lại điều đã viết |

::: {.verse}
**Ông giữ đèn chúc ngủ ngon**

| Ba mươi năm bậc nối nhau,
|     Thắp xong ngọn trước, ngọn sau còn chờ.
| Một que diêm nhỏ, ai ngờ,
|     Tay đồng chuyền lửa đến giờ chưa thôi.
|
| Khuya rồi, ngủ nhé, bạn ơi,
|     Bậc nào cũng sáng, trên trời cũng sao.
:::

## Cánh cửa tiếp theo

Sáng hôm sau, mọi người chia tay. Ông giữ đèn tặng mỗi người một thứ mà ông không cần nữa. Alice được que diêm cuối cùng trong hộp. Oliver được hai cái can dầu cũ, một cái đựng ba lít, một cái đựng năm lít, cả hai đều không có vạch chia. Euclid không tặng ai cái gì, chỉ đi tiễn đến chỗ ngoặt đầu tiên.

Giáo sư Abel nhấc thử hai cái can, rồi nhìn lên cầu thang lần nữa. Leo từng bậc một thì đến được mọi bậc, ông bảo, và cả chương này chỉ nói có thế. Nhưng nếu mỗi bước là ba bậc hoặc năm bậc, và được phép đi xuống, thì đến được những bậc nào?

![Hình 6. Một bước ba bậc và một bước năm bậc đi lên từ bậc 0, và một bước ba bậc đi xuống từ bậc 5.](figs/06-vi.svg)

Oliver bước lên bậc $5$, xuống ba bậc thì đến bậc $2$, định xuống ba bậc nữa thì hết cầu thang. Cậu quay lại, nhìn vào cái can nhỏ hơn mà nghĩ ngợi. *Cậu có đến được bậc $1$ không? Và chuyện ấy thì liên quan gì đến hai cái can?*
