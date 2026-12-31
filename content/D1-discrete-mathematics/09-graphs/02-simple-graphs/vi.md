---
title: Giữa hai chấm tối đa một đường
form: 2
quote: "Cầu riêng. Cầu này dẫn đến chỗ tôi. Xin chùi giày ở cả hai đầu."
by: "Tấm biển trong một khu vườn trên đảo Emmisk"
---

Ba anh em nhà nọ trên đảo Allisk đã chín năm không nói với nhau câu nào. Trước đó thì họ có nói, và nói hơi quá, về cây cầu sang đảo Borrisk. Ai cũng muốn được xây. Rốt cuộc ai cũng xây thật: một cầu đá, một cầu gỗ và một cầu dây, nằm sát cạnh nhau, để sáng sáng đi mua bánh mì khỏi ai phải chào ai.

Bà giữ bản đồ thì phải vẽ hết những thứ ấy. Ngoài cửa cảng có năm hòn đảo nhỏ là Allisk, Borrisk, Cattisk, Dunnisk và Emmisk. Trên Emmisk có một ông rất mê cầu mà lại ghét đi xa, nên ông xây một cây cầu bắt đầu ở vườn nhà mình và kết thúc cũng ở vườn nhà mình. Tấm bản đồ năm đảo của bà vì thế có tám đường.

Rồi có thư của bưu điện. Ông trưởng bưu điện cảm ơn tấm bản đồ rất đẹp, nhưng ông chỉ hỏi một điều: *giữa hai đảo nào thì có cầu?* Phiền bà bỏ giúp những thứ còn lại. Oliver gọt bút chì, Alice cầm cục tẩy. Trên một tấm bản đồ như vậy phải giữ lại những gì, và nhiều nhất thì có thể có bao nhiêu đường?

## Đường sinh ba và một đường quay về

![Hình 1. Năm hòn đảo với đủ tám cây cầu. Ba anh em xây cầu cạnh nhau, còn cây cầu trên Emmisk thì quay về chỗ cũ.](figs/01-vi.svg)

Như ở truyện 9.1, mỗi đảo thành một dấu chấm, mỗi cây cầu thành một đường nối, còn bút chì đặt chúng ở đâu thì không quan trọng. Đó là một đồ thị. Năm chấm được gọi là $a,b,c,d,e$, theo chữ đầu của tên đảo.

Alice đọc lại câu hỏi. Nếu giữa $a$ và $b$ có cầu đá thì câu trả lời cho hai đảo này là "có". Thêm cầu gỗ bên cạnh thì cũng chỉ là "có" thêm lần nữa. Vậy trong ba đường bỏ được hai. Cây cầu trên Emmisk bắt đầu ở $e$ và kết thúc ở $e$. Đường như thế gọi là **khuyên**. Ông trưởng bưu điện hỏi về hai đảo, nên cái khuyên này cũng bỏ. Còn lại năm đường: $ab,ac,bc,cd,de$.

::: {.verse}
**Ba anh em**

| Anh cả xây cầu đá,
| Anh thứ ghép gỗ dày,
| Chú út giăng thừng bện
| Sát ngay hai cầu này.
|
| Người đưa thư chỉ hỏi:
| "Có lối sang kia không?"
| Một cầu lên tiếng: "Có!"
| Hai cầu ngủ giấc nồng.
:::

Thứ còn lại có một cái tên ngắn: **đơn đồ thị**. Nó gồm một tập hợp $V$ các chấm và một tập hợp $E$ các cặp, mỗi cặp là hai chấm khác nhau. Người ta viết $G=(V,E)$. Ở đây chữ thường chỉ các đảo, chữ hoa chỉ cả một tập hợp:

$$V=\{a,b,c,d,e\},\qquad E=\{ab,ac,bc,cd,de\}$$

Luật "giữa hai chấm tối đa một đường" đã có sẵn trong cách viết ấy. Chương 1 đã kể rằng một tập hợp không chứa cùng một thứ hai lần, nên cặp $ab$ hoặc có mặt, hoặc không. Còn cặp gồm hai chấm khác nhau thì không thể là $ee$. Nhân tiện, $ab$ và $ba$ là một cặp, vì cây cầu không có đầu trước đầu sau.

![Hình 2. Đơn đồ thị của năm hòn đảo. Mỗi cặp được nối có một đường.](figs/02-vi.svg)

Tấm bản đồ cũ không sai. Nó dành cho những câu hỏi khác.

| Câu hỏi | Cần gì |
|---|---|
| Không có thuyền thì thư có sang được $b$ từ $a$ không? | Một đơn đồ thị |
| Nếu cầu đá đóng cửa, bên cạnh còn cầu nào không? | Một đồ thị có đường nối trùng nhau |
| Ai phải trả tiền cho bao nhiêu cây cầu? | Đủ cả tám đường |

## Láng giềng

Hai chấm có đường nối gọi là hai **láng giềng**, hay hai chấm **kề nhau**. Láng giềng ngoài đời thì ở gần, còn láng giềng ở đây có thể ở rất xa, miễn là có đường nối. Tập hợp mọi láng giềng của $c$ viết là $N(c)$, còn số láng giềng là bậc của $c$, viết là $\deg(c)$. Trong đơn đồ thị, đó cũng là số đường nối ở $c$, vì mỗi đường dẫn tới một láng giềng khác.

| Đảo | Láng giềng | Bậc |
|---|---|---:|
| $a$, Allisk | $b,c$ | 2 |
| $b$, Borrisk | $a,c$ | 2 |
| $c$, Cattisk | $a,b,d$ | 3 |
| $d$, Dunnisk | $c,e$ | 2 |
| $e$, Emmisk | $d$ | 1 |

Nếu $a$ là láng giềng của $c$ thì $c$ là láng giềng của $a$. Điều này luôn đúng. Oliver muốn đi thêm một bước: láng giềng của láng giềng thì cũng là láng giềng. Cái đó thì có khi sai, bảng trên cho thấy ngay. $a$ và $c$ kề nhau, $c$ và $d$ kề nhau, mà $a$ không có đường sang $d$. Thư từ Allisk đi Dunnisk phải đổi cầu ở Cattisk.

![Hình 3. Các láng giềng của c được khoanh tròn. Đảo e không được khoanh, vì e chỉ kề với d.](figs/03-vi.svg)

Giả sử bão cuốn mất cầu $de$ thì Emmisk không còn láng giềng nào, và bậc của nó là $0$. Một chấm như thế gọi là chấm **cô lập**. Nó vẫn ở trên bản đồ. Đồ thị có thể có chấm mà không có đường, chứ không thể có đường mà thiếu hai chấm của nó.

## Nhiều nhất bao nhiêu đường

"Hai mươi lăm," Oliver nói. "Năm đảo, mỗi đảo nối với năm đảo." Nhưng rồi cậu nhớ tới ông chủ vườn trên Emmisk và rút lại năm đường. Mỗi đảo nối được với bốn đảo khác, vị chi $5\cdot4=20$.

Có điều cậu đã đếm mỗi cây cầu ở cả hai bờ. Cầu $ab$ nằm trong số bốn cầu của Allisk, rồi lại nằm trong số bốn cầu của Borrisk. Vậy $20$ là hai lần số cặp, và số cặp là $10$. Thay năm đảo bằng $n$ đảo, lý do ấy vẫn cho số cặp là

$$\frac{n(n-1)}2$$

Một đơn đồ thị có $n$ chấm thì có nhiều nhất ngần ấy đường, vì không còn cặp nào nữa. Khi có đủ tất cả các đường, đồ thị được gọi là **đầy đủ**.

Hình 4 đếm mười đường ấy theo một cách khác. Các đảo đến lần lượt, đảo nào mới đến cũng nối với tất cả các đảo đã có mặt. Đảo đầu tiên không đem đến đường nào, đảo thứ hai đem đến một, đảo thứ ba hai, rồi ba, rồi bốn: $0+1+2+3+4=10$.

![Hình 4. Năm chấm với đủ mười đường. Con số ghi bên mỗi chấm cho biết chấm ấy đến thì thêm bao nhiêu đường mới.](figs/04-vi.svg)

| Số chấm $n$ | 2 | 3 | 4 | 5 | 10 | 100 |
|---|---:|---:|---:|---:|---:|---:|
| Nhiều nhất bao nhiêu đường | 1 | 3 | 6 | 10 | 45 | 4950 |

Con số này xuất hiện ở mọi nơi mà ai cũng gặp mỗi người khác đúng một lần. Mười kỳ thủ, hai người bất kỳ đấu với nhau một ván, cần $45$ ván cờ. Một trăm khách bắt tay nhau đủ lượt là $4950$ cái bắt tay, và chủ nhà đừng nên đợi xong mới dọn xúp.

## Cuộc thi không thể ai cũng thắng

Sau lá thư còn một tờ nữa. Hội đồng cảng treo giải: đảo nào có số láng giềng không trùng với đảo nào khác thì được một chiếc chuông bạc. Hiện giờ các con số là $2,2,3,2,1$. Như thế Cattisk được chuông nhờ số $3$, Emmisk được chuông nhờ số $1$, còn ba đảo kia đành thôi.

Oliver thấy vậy là không công bằng. Đằng nào người ta cũng sắp xây cầu mới. Sao không tính trước cho năm con số đều khác nhau, để đảo nào cũng có chuông? Các số có thể dùng thì tìm ra ngay: $0,1,2,3$ và $4$. Năm con số, năm hòn đảo! Cậu vẽ đến khi bút chì cụt ngủn. Bản vẽ nào cũng có hai đảo trùng số.

Bạn thử trước khi đọc tiếp nhé. Năm chấm, giữa hai chấm tối đa một đường, và không có hai bậc nào bằng nhau.

Alice nhìn vào hai đầu danh sách của cậu. Nếu có năm số khác nhau thì phải dùng hết $0,1,2,3,4$. Có một đảo mang số $4$, nghĩa là nối với mọi đảo khác. Có một đảo mang số $0$, nghĩa là không nối với đảo nào. Vậy giữa hai đảo ấy có đường hay không?

![Hình 5. Đảo có 4 láng giềng nối với tất cả. Đảo có 0 láng giềng không nối với ai. Hai đảo ấy không thể cùng ở trên một bản đồ.](figs/05-vi.svg)

Đảo thứ nhất nối với mọi đảo, đảo thứ hai không nối với đảo nào. Hai điều ấy không thể cùng đúng. Vậy bậc $0$ và bậc $4$ không bao giờ ở chung một bản đồ. Năm đảo chỉ còn nhiều nhất bốn bậc khác nhau để chia, nên phải có hai đảo trùng số. (Năm lá thư bỏ vào bốn hộp: đó là nguyên lý Dirichlet của Chương 4.) Lý do ấy đúng cho mọi đơn đồ thị có từ hai chấm trở lên. Với $n$ chấm, các số chạy từ $0$ đến $n-1$, và số đầu với số cuối luôn loại trừ nhau. Riêng đồ thị một chấm là ngoại lệ, vì chấm ấy không có ai để mà trùng.

Vậy Oliver làm được tốt nhất đến đâu? Năm chuông thì không được. Bốn chuông cũng không. Giả sử bốn đảo có chuông, và ta nhìn sang đảo thứ năm. Nếu số của nó trùng với số của một trong bốn đảo kia thì đảo kia mất chuông. Vậy số của nó khác cả bốn số kia. Nhưng thế thì cả năm số khác nhau, điều ta vừa thấy là không thể. Ba chuông thì được: Oliver vẽ $ab,ac,ad,ae,bc,bd$, và các bậc là $4,3,2,2,1$.

![Hình 6. Bản vẽ tốt nhất: ba đảo được chuông. Hai đảo cùng số 2 thì không.](figs/06-vi.svg)

Còn nếu cho phép đường nối trùng nhau, và đếm số cầu thay vì số láng giềng? Khi ấy hãy vẽ ba chấm $x,y,z$ với một đường $xz$ và hai đường $yz$. Số đầu đường nối ở ba chấm là $1$, $2$ và $3$. Ba số đều khác nhau, vậy điều ta vừa chứng minh chỉ đúng với đơn đồ thị.

## Danh sách và bản đồ

Viết các bậc của một đồ thị từ lớn đến nhỏ, ta được **dãy bậc** của nó. Dãy bậc của năm hòn đảo là $3,2,2,2,1$. Hội đồng chỉ muốn giữ danh sách này và vứt bản đồ đi. Danh sách ngắn hơn, lại không lem mực. Nhưng danh sách không kể hết mọi chuyện.

![Hình 7. Hai đồ thị cùng có danh sách 3, 2, 2, 2, 1. Đồ thị bên trái có một vòng ba chấm, đồ thị bên phải có một vòng bốn chấm.](figs/07-vi.svg)

Trái hẳn với cuộc thi, có những đồ thị mà bậc nào cũng bằng nhau. Chúng gọi là đồ thị **đều**. Trong một chiếc vòng, chấm nào cũng có bậc $2$. Khi mọi người khiêu vũ từng đôi và đường nối nghĩa là "nhảy với", ai cũng có bậc $1$. Các đỉnh và cạnh của một con xúc xắc là một đồ thị trong đó mỗi đỉnh có bậc $3$.

## Con đường đã đi

![Hình 8. Vì sao trong năm đảo có hai đảo trùng số.](figs/08-vi.svg)

Ông trưởng bưu điện nhận được năm đường của mình. Hội đồng cảng gửi đi hai chiếc chuông, những chiếc kia cất lại vào hộp. Kèm bản vẽ có một lá thư lễ phép, và dưới cùng Alice chép mấy câu này.

::: {.verse}
**Năm chiếc chuông**

| Đảo này quen khắp, đảo kia
|     Chẳng quen ai cả, sớm khuya một mình.
| Vẽ chung vào một tấm hình,
|     Bút cùn, giấy rách, thình lình hiểu ra:
|
| Năm nơi, bốn số thôi mà,
|     Thế nào cũng có hai nhà trùng nhau.
:::

Danh sách thì Oliver giữ, vì không ai khác cần. Trong lúc trà nguội dần, cậu cộng thử ở mặt sau lá thư: $3+2+2+2+1=10$. Trên bản đồ có năm đường. Cậu lấy bản vẽ ba chuông ra cộng, $4+3+2+2+1$ được $12$, mà ở đó có sáu đường. Cả hai lần đều gấp đôi số đường. Có phải tình cờ không?

## Bí mật toán học

> **Đơn đồ thị:** $G=(V,E)$, trong đó $V$ là một tập hợp các đỉnh và $E$ là một tập hợp các cạnh. Mỗi cạnh là một cặp gồm hai đỉnh khác nhau. Vì vậy giữa hai đỉnh có nhiều nhất một cạnh, và không có cạnh nào nối một đỉnh với chính nó.
>
> **Láng giềng và bậc:** hai đỉnh là láng giềng của nhau, hay **kề nhau**, nếu có một cạnh nối chúng. $N(v)$ là tập hợp các láng giềng của $v$. Trong đơn đồ thị, bậc là $\deg(v)=|N(v)|$. Đỉnh có bậc $0$ gọi là đỉnh **cô lập**.
>
> **Có bao nhiêu cạnh:** đơn đồ thị có $n$ đỉnh thì có nhiều nhất $n(n-1)/2$ cạnh. Nếu có đủ tất cả thì đồ thị là **đầy đủ**.
>
> **Hai bậc bằng nhau:** trong mỗi đơn đồ thị có một số hữu hạn $n\ge2$ đỉnh, luôn có hai đỉnh cùng bậc.
>
> **Dãy bậc:** các bậc viết từ lớn đến nhỏ. Bậc nhỏ nhất viết là $\delta(G)$, bậc lớn nhất viết là $\Delta(G)$. Nếu cả hai cùng bằng $k$, đồ thị gọi là **$k$-đều**.

$|N(v)|$ là số phần tử của tập hợp $N(v)$. Hai ký hiệu $\delta$ và $\Delta$ là chữ delta thường và chữ delta hoa của tiếng Hy Lạp: chữ nhỏ cho bậc nhỏ nhất, chữ lớn cho bậc lớn nhất. Với năm hòn đảo, $\delta(G)=1$ và $\Delta(G)=3$.

## Sổ tay của Alice

| Ý | Hình để nhớ | Dùng để làm gì |
|---|---|---|
| Đơn đồ thị | Một cầu trả lời, hai cầu ngủ | Chỉ hỏi ai nối với ai |
| Láng giềng | Ba vòng khoanh quanh $a$, $b$ và $d$ | Đọc ngay những gì cách một đường nối |
| Nhiều nhất $n(n-1)/2$ | Mỗi cầu bị đếm ở cả hai bờ | Đếm ván cờ, cái bắt tay, mọi cặp phải thử |
| Hai bậc bằng nhau | Đảo mang số 4 và đảo mang số 0 | Chứng minh một kế hoạch không thể có |
| Dãy bậc | Hai bản đồ cùng danh sách 3, 2, 2, 2, 1 | Mô tả ngắn gọn, nhưng có quên |

## Thử nghĩ xem

1. Một bữa tiệc có bảy người, vài người trong đó quen nhau. Có chắc hai người nào đó quen cùng một số khách không?
2. Một đơn đồ thị có tám chấm và $28$ đường. Nó trông như thế nào?
3. Trong một đơn đồ thị năm chấm, người ta bỏ đi một chấm có bậc $4$. Mỗi bậc còn lại giảm bao nhiêu?

::: {.answers}
**Lời giải.** 1. Có. Cho mỗi đường nối nghĩa là hai người quen nhau. Đó là một đơn đồ thị bảy chấm, nên có hai chấm cùng bậc. Số $0$ và số $6$ không thể cùng xuất hiện. 2. Đó là đồ thị đầy đủ, vì $8\cdot7/2=28$ là số lớn nhất có thể. Chấm nào cũng nối với bảy chấm kia. 3. Giảm một. Chấm bị bỏ từng nối với cả bốn chấm kia, nên mỗi chấm ấy mất đúng một láng giềng.
:::

## Ghi chú lịch sử

**Cuốn sách vứt bỏ hình học.** Cuốn giáo trình đầu tiên về đồ thị ra mắt ở Leipzig năm 1936. Tác giả là Dénes Kőnig, dạy học ở Budapest, và nhan đề cho biết sách nói về đồ thị hữu hạn và vô hạn. Trong lời nói đầu ông giải thích cách nhìn của mình. Ông không gán cho đỉnh và cạnh của đồ thị một nội dung hình học nào. Đỉnh là một thứ phân biệt được với các đỉnh khác, còn cạnh chẳng qua là hai đầu mút gộp lại. Đó chính là cạnh hiểu như một cặp, đúng thứ ông trưởng bưu điện cần, không có chiều dài và không có chỗ đứng trên giấy.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Dénes König", MacTutor, Đại học St Andrews, đọc ngày 31 tháng 12 năm 2026.*
