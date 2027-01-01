---
title: Dãy đèn trên cửa
form: 2
quote: "Năm nay tôi bị thay bảy lần, mà lần nào cũng chẳng phải lỗi của tôi."
by: "Bóng đèn ở ngọn đèn số 5"
---

Ai muốn về nhà cũng phải đi dưới dãy đèn, và vì thế ai cũng về muộn. Trên cánh cửa lớn của tòa nhà trên cầu tàu treo mười hai ngọn đèn thành một hàng, bên dưới có mười cái cần gạt bằng sắt thò ra khỏi tường. Mười một ngọn đang sáng. Người thợ đèn ngồi trên đỉnh thang, đang lắp bóng mới vào ngọn số $5$, chiếc bóng thứ bảy trong năm. Chiếc bóng cũ lắp vào ngọn nào khác cũng sáng rất tốt. Cạnh cửa treo một tấm bảng: "THẮP SÁNG CẢ MƯỜI HAI, HOẶC CHỈ RA VÌ SAO KHÔNG."

Khách đã mặc sẵn áo khoác, thi nhau gạt cần và gọi to các con số. Alice và Oliver đặt ô xuống. Họ sẽ cần đến nửa nào của tấm bảng, nửa đầu hay nửa sau?

## Mười hai ngọn đèn và mười cái cần

Các ngọn đèn mang số từ $1$ đến $12$, tính từ trái. Cần $1$ tác động lên các ngọn $1$, $2$ và $3$, cần $2$ lên các ngọn $2$, $3$ và $4$, cứ thế đến cần $10$, tác động lên các ngọn $10$, $11$ và $12$. Khi gạt một cần, cả ba ngọn của cần ấy đều thay đổi: ngọn đang sáng thì tắt, ngọn đang tắt thì sáng lên.

![Hình 1. Dãy đèn lúc đầu. Mọi ngọn đều sáng, trừ số 5. Mỗi cần trong mười cái cần bên dưới tác động lên ba ngọn đèn cạnh nhau.](figs/01-vi.svg)

Gạt các cần theo thứ tự nào cũng như nhau, vì mỗi ngọn đèn chỉ đếm xem mình được đổi bao nhiêu lần. Và một cần được gạt hai lần thì coi như chưa gạt. Vậy với mỗi cần chỉ phải quyết định một điều: gạt hay để yên.

Ở nhà, bạn hãy đặt mười hai đồng xu thành hàng, tất cả ngửa trừ đồng thứ năm. Mỗi nước đi lật ba đồng cạnh nhau. Hãy thử một lúc xem có được mười hai mặt ngửa không.

Oliver có một kế hoạch gọn gàng. Cậu đi từ trái sang phải, và gặp ngọn đèn tắt đầu tiên thì gạt cái cần mang cùng số với ngọn ấy. Như thế cậu không bao giờ làm hỏng những gì đã qua. Cần $5$ làm ngọn $5$ sáng lên, và ngọn $6$, ngọn $7$ tắt. Cần $6$ làm hai ngọn này sáng lên, và ngọn $8$ tắt. Rồi đến cần $8$ và cần $9$. Bây giờ mọi ngọn đều sáng trừ số $11$, mà cần $11$ thì không có.

![Hình 2. Đường đi của Oliver từ trái sang phải. Chỗ tối dời từ 5 đến 8, rồi từ 8 đến 11.](figs/02-vi.svg)

"Gạt tất cả cùng một lúc đi!" có người gọi. Người thợ đèn vác thang, cầm bóng, dời sang ngọn số $11$.

## Một số đếm im lặng

Chẵn lẻ có giúp được không? Mười hai là số chẵn, và lúc đầu có $11$ ngọn sáng. Một cái cần có thể gặp ba ngọn tắt, hai ngọn, một ngọn hoặc không ngọn nào. Vậy số ngọn sáng thay đổi $+3$, $+1$, $-1$ hoặc $-3$. Lần nào đó cũng là một số lẻ, nên số ngọn sáng đổi chẵn lẻ sau mỗi lần gạt: lẻ, chẵn, lẻ, chẵn. Sau một số lẻ lần gạt, số ấy chẵn, mà mười hai cũng chẵn.

Vậy số đếm này không phản đối gì. Ta chỉ biết thêm rằng số lần gạt sẽ phải là số lẻ. Phải đếm các ngọn đèn theo cách khác.

Mỗi cần tác động lên ba ngọn cạnh nhau, nên ta hãy lấy ba màu và lần lượt sơn cho chúng. Ngọn $1$ màu đỏ, ngọn $2$ màu vàng, ngọn $3$ màu xanh lam, rồi lại đỏ, vàng, xanh lam, cứ thế đến hết.

![Hình 3. Các ngọn đèn có ba màu. Mỗi cần, dù ở đâu, đều có một ngọn đỏ, một ngọn vàng và một ngọn xanh lam. Trong hình là cần số 6.](figs/03-vi.svg)

Ba ngọn cạnh nhau luôn có ba màu khác nhau. Vậy mỗi cần làm đổi đúng một ngọn đỏ, một ngọn vàng và một ngọn xanh lam. Số ngọn đỏ đang sáng tăng hoặc giảm $1$, và hai số kia cũng thế. Cả ba số đổi từ chẵn sang lẻ hoặc từ lẻ sang chẵn, và chúng đổi cùng một lúc.

| Số lần đã gạt | Đỏ sáng | Vàng sáng | Xanh lam sáng |
|---|---|---|---|
| chưa lần nào | $4$, chẵn | $3$, lẻ | $4$, chẵn |
| $1;3;5;\dots$ | lẻ | chẵn | lẻ |
| $2;4;6;\dots$ | chẵn | lẻ | chẵn |

Ta nói hai số *cùng kiểu* nếu chúng cùng chẵn hoặc cùng lẻ, và *khác kiểu* nếu một số chẵn còn một số lẻ. Đỏ và xanh lam luôn cùng kiểu, còn vàng luôn khác kiểu với cả hai. Nhưng nếu cả mười hai ngọn cùng sáng thì có $4$ ngọn đỏ, $4$ ngọn vàng và $4$ ngọn xanh lam, tất cả đều chẵn. Điều đó không bao giờ xảy ra. Cũng không thể làm cho tất cả cùng tắt, vì khi ấy ba số là $0$, $0$ và $0$, lại cùng chẵn. Đây là một **bất biến**, một điều mà không nước đi hợp lệ nào làm thay đổi: vàng khác đỏ, và vàng khác xanh lam.

Vậy tốt nhất là mười một ngọn. Ngọn nào được phép tắt? Nếu là một ngọn đỏ thì có $3$ ngọn đỏ, $4$ ngọn vàng và $4$ ngọn xanh lam đang sáng, và vàng cùng kiểu với xanh lam. Với một ngọn xanh lam thì cũng hỏng như thế. Chỉ một ngọn vàng mới có thể là ngọn tắt. Số $5$ vốn màu vàng, và Oliver đã đưa chỗ tối đi tiếp đến $8$ rồi đến $11$. Nếu ngay từ đầu cậu gạt cần $2$ và cần $3$ thì chỗ tối đã về số $2$.

::: {.verse}
**Mười hai ngọn đèn**

| Đỏ vàng lam, đỏ vàng lam,
| Cần nào cũng phải cùng làm cả ba.
| Mỗi màu đổi một, thế là
| Số nào đang chẵn hóa ra lẻ liền.
| Vàng luôn một kiểu đứng riêng,
| Đỏ, lam cùng kiểu một bên với nhau.
| Mười hai đèn sáng? Còn lâu!
| Ba màu cùng chẵn, tìm đâu bây giờ?
:::

## Còn mọi thứ khác?

Alice cầm bút chì, định viết lý do xuống dưới tấm bảng. Rồi cô dừng lại. Bất biến cho biết điều gì không thể. Nhưng trong số những hình mà các màu cho phép, biết đâu vẫn có hình chẳng ai tìm ra được. Liệu còn một luật thứ hai mà ta chưa thấy?

Vậy hãy để ai đó ước một hình bất kỳ mà các màu cho phép. Người thợ đèn ước chỉ ngọn số $2$ sáng, vì như thế ông đỡ phải lau. Hình ấy có $0$ ngọn đỏ, $1$ ngọn vàng và $0$ ngọn xanh lam, nên được phép. Bây giờ cách làm gọn gàng của Oliver có ích. Ta đi từ trái sang phải và so từng ngọn với điều ước. Nếu sai thì gạt cái cần mang số của ngọn ấy. Cái cần này không đụng đến ngọn nào ở xa hơn về bên trái, nên những gì đã đúng thì vẫn đúng.

![Hình 4. Điều ước "chỉ ngọn số 2". Sáu cái cần lần lượt chỉnh đúng các ngọn từ 1 đến 10. Ngọn 11 và ngọn 12 tự đúng theo.](figs/04-vi.svg)

Với mười cái cần, lúc nào cũng chỉnh được các ngọn từ $1$ đến $10$ theo ý muốn. Nhưng ai lo cho ngọn $11$ và $12$? Chính là các màu. Bây giờ mọi ngọn đỏ đều đúng, vì ngọn đỏ cuối cùng là số $10$. Vậy số ngọn đỏ sáng bằng đúng số trong điều ước. Vàng luôn khác kiểu với đỏ, cả trong dãy đèn của ta lẫn trong điều ước. Vậy số ngọn vàng sáng đã đúng về chẵn lẻ, mà chỉ còn một ngọn vàng chưa kiểm tra là số $11$. Nếu riêng ngọn ấy sai thì chẵn lẻ cũng sai. Vậy ngọn ấy đúng. Với màu xanh lam và số $12$ cũng như thế.

Mọi hình mà các màu cho phép đều đến được. Một bất biến như vậy gọi là **bất biến đầy đủ**: điều gì không bị cấm thì thật sự làm được.

## Đếm cả hai phía

Ta có thể kiểm tra điều đó bằng cách đếm. Mỗi ngọn đèn sáng hoặc tắt, nên có $2^{12}=4096$ hình. Mỗi cái cần được gạt hoặc không, nên có $2^{10}=1024$ cách chọn. Hai cách chọn khác nhau không bao giờ cho cùng một hình. Hãy đi từ trái sang, tìm cái cần đầu tiên được gạt ở cách này mà để yên ở cách kia, chẳng hạn cần $4$. Trước đó hai dãy đèn giống hệt nhau. Bây giờ ngọn $4$ đổi ở dãy này mà không đổi ở dãy kia, và không cái cần nào về sau đụng đến ngọn $4$ nữa. Vậy hai hình khác nhau ở ngọn ấy. Vậy các cần tạo ra $1024$ hình. Các màu cũng cho phép đúng $1024$ hình: mười ngọn đầu được tự do, và khi ấy hai ngọn cuối chỉ còn một khả năng.

Còn $3072$ hình kia thì sao? Chúng thuộc về những họ khác, và không cái cần nào dẫn từ họ này sang họ kia.

| Họ | Số hình | Một ví dụ |
|---|---:|---|
| vàng khác đỏ và xanh lam | $1024$ | chỉ số $5$ tắt |
| đỏ khác vàng và xanh lam | $1024$ | chỉ số $4$ tắt |
| xanh lam khác đỏ và vàng | $1024$ | chỉ số $6$ tắt |
| cả ba cùng kiểu | $1024$ | cả mười hai ngọn sáng |

![Hình 5. Bốn họ, mỗi họ có 1024 hình. Mọi cái cần đều ở lại trong một họ, và dãy đèn trên cửa thuộc họ thứ nhất.](figs/05-vi.svg)

Một bất biến đúng thì chưa chắc đã đầy đủ. Giả sử cần $10$ bị gỉ cứng. Khi ấy luật của các màu vẫn đúng, vì mỗi cần còn lại vẫn đổi một ngọn của mỗi màu. Nhưng bây giờ chỉ có $512$ hình, trong khi các màu vẫn cho phép $1024$. Ở đây có một luật thứ hai, và luật ấy rất giản dị: ngọn $12$ luôn sáng, vì không cái cần nào với tới nữa.

Vậy sau mỗi câu "không làm được", ta nên hỏi: mọi thứ khác có làm được không? Hãy đếm những gì bất biến cho phép, rồi đếm những gì các nước đi tạo ra. Nếu hai số bằng nhau thì không thiếu gì cả. Nếu không bằng, hãy đi tìm luật thứ hai.

## Con đường đã đi

Alice viết xuống dưới tấm bảng: "Hãy lần lượt sơn các ngọn đèn đỏ, vàng, xanh lam. Vàng luôn khác kiểu. Mười một là tốt nhất, và mọi hình khác mà các màu cho phép đều làm được." Người thợ đèn ngồi trên cao đọc. Ông vặn chiếc bóng tốt trở lại, rồi nhờ mọi người cứ để ngọn số $11$ tắt, vì từ chỗ ấy đến bữa tối của ông không xa.

![Hình 6. Từ một ngọn đèn tắt đến một bất biến nói hết mọi điều.](figs/06-vi.svg)

::: {.verse}
**Nửa còn lại**

| Điều không làm được, biết rồi,
| Hỏi thêm làm được, ai ơi, những gì?
| Từ bên trái, bước đều đi,
| Gặp đèn sai ý, gạt thì đèn ngoan.
| Hai đèn cuối chẳng phải bàn,
| Ba màu đã định, vẹn toàn cả hai.
| Hình nào màu chẳng chê sai,
| Cứ đi như thế, gạt hoài cũng ra.
:::

Người giữ cốc đứng trong đám đông từ lúc nào, những chiếc cốc nằm trong một hộp mũ. Ông nhìn dãy đèn rất lâu. Dưới dãy đèn này chẳng giấu gì cả, cuối cùng ông nói, và ông thích trò ấy nhất. Rồi ông giữ cửa cho hai bạn. Bên ngoài nghe thấy tiếng biển. Ông nói thêm rằng ngày mai, từ mười giờ, những chiếc cốc của ông sẽ bày trên bàn, và ai cũng có thể đến để gạt, lật, xé bất cứ thứ gì mình thích. Ta thử trò nào trước?

## Bí mật toán học

> **Một bất biến là đầy đủ nếu hai hình có cùng giá trị luôn biến được thành nhau. Muốn biết đó có phải là bất biến không, ta xét từng loại nước đi. Muốn biết bất biến ấy đã đầy đủ chưa, ta phải chỉ ra một đường đi.**

Gọi $d$, $v$ và $x$ là số ngọn đỏ, vàng và xanh lam đang sáng. Mỗi cần làm cả ba số thay đổi $1$, tăng hoặc giảm. Vậy $d+v$ và $v+x$ thay đổi $-2$, $0$ hoặc $2$, và mãi mãi là số lẻ:

$$
d+v\equiv1,\qquad v+x\equiv1\pmod 2
$$

Ta đọc như sau: trong hai số đỏ và vàng có đúng một số chẵn, trong hai số vàng và xanh lam cũng vậy. Với một hàng $n$ ngọn đèn và $n-2$ cái cần, mỗi cần ba ngọn cạnh nhau, có $2^n$ hình, và các cần đến được

$$
2^{n-2}=\frac{2^n}4
$$

hình, tức là một phần tư. Với $n=12$, đó là $1024$. Cách chứng minh từ trái sang phải dùng được cho mọi $n$ từ $3$ trở lên.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Sơn màu lần lượt | Ba ngọn cạnh nhau, ba màu | Làm cho mọi nước đi giống nhau |
| Các số cùng đổi | Ba người luôn cùng lúc đổi từ ngồi sang đứng hoặc từ đứng sang ngồi | Thấy rằng cùng kiểu thì mãi cùng kiểu, khác kiểu thì mãi khác kiểu |
| Từ trái sang phải | Chỗ tối dời dần đến cuối hàng | Chỉ ra cách đến được một hình |
| Bất biến đầy đủ | Mười ngọn được chỉnh, hai ngọn đi theo | Biết rằng không thiếu luật thứ hai nào |
| Đếm cả hai phía | Bốn họ, mỗi họ $1024$ hình | Kiểm tra xem bất biến đã đầy đủ chưa |

## Thử nghĩ xem

1. Có làm được hình mà chỉ ngọn số $5$ sáng không? Còn hình mà chỉ ngọn số $4$ sáng?
2. Trong một hàng nhỏ có sáu ngọn đèn và bốn cái cần, lúc đầu tất cả đều tắt. Có bao nhiêu hình, và đến được bao nhiêu hình? Có thể làm cả sáu ngọn cùng sáng không?
3. Bây giờ lúc đầu mọi ngọn đều tắt, và có bảy ngọn với năm cần, hoặc tám ngọn với sáu cần, hoặc chín ngọn với bảy cần. Hàng nào có thể sáng hết?

::: {.answers}
**Lời giải.**

1. Chỉ ngọn $5$: $0$ đỏ, $1$ vàng, $0$ xanh lam. Vàng khác kiểu, nên đến được. Chỉ ngọn $4$: $1$ đỏ, $0$ vàng, $0$ xanh lam. Ở đây vàng cùng kiểu với xanh lam, nên không bao giờ được.
2. Có $2^6=64$ hình, và đến được $2^4=16$ hình. Cả sáu ngọn sáng nghĩa là mỗi màu hai ngọn, cả ba số đều chẵn, như lúc đầu. Cần $1$ và cần $4$ làm được việc ấy.
3. Lúc đầu cả ba số là $0$, tức là cùng kiểu, và chúng luôn cùng kiểu. Với bảy ngọn thì có $3$ đỏ, $2$ vàng và $2$ xanh lam, với tám ngọn là $3$, $3$ và $2$: không bao giờ được. Với chín ngọn là $3$, $3$ và $3$, và các cần $1$, $4$, $7$ làm được.
:::

## Ghi chú lịch sử

**Cả một bức tường đèn.** Trong trò chơi có tên Lights Out, các ngọn đèn không treo thành hàng mà lấp đầy một hình chữ nhật, và mỗi công tắc làm đổi ngọn đèn của mình cùng các ngọn kề bên trái, bên phải, bên trên và bên dưới. Ở đó thứ tự cũng không quan trọng, và mỗi công tắc được bấm một lần hoặc không bấm. Có người hỏi liệu lúc nào cũng đi được từ "tất cả sáng" đến "tất cả tắt" không. Năm 1989, K. Sutner chứng minh rằng với mọi bảng hình vuông, dù lớn đến đâu, điều đó đều làm được. Nhưng trên một số bảng vuông, chẳng hạn bảng bốn nhân bốn ngọn, lại có những hình khác không bao giờ tắt hết được. Vậy ở đó cũng cần cả hai câu hỏi: điều gì không thể, và mọi thứ còn lại có làm được không?

*Nguồn: Eric W. Weisstein, cùng Margherita Barile, "Lights Out Puzzle", MathWorld.*
