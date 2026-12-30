---
title: Vận tốc cũng không bỏ sót gì
form: 2
quote: "Bốn mươi năm nay ngày nào tôi cũng chạy qua tấm biển ấy. Lần nào tôi cũng nhìn sang bên kia."
by: "Bác đưa thư, khi được hỏi về luật cũ"
---

Luật về số mười hai già hơn cả bà thẩm phán, và từ ngày có luật chưa một ai phải nộp tiền. Luật ghi trên một tấm biển bên đường ven hồ: ai chạy đúng mười hai kilômét một giờ thì nộp một đồng curon. Trên biển không viết "nhanh hơn mười hai", cũng không viết "chậm hơn mười hai". Đúng mười hai. Oliver thích luật này ngay, vì giữ luật chẳng tốn chút công nào. Ở cối xay cậu chạy năm kilômét một giờ, sáu phút sau, trên cầu, cậu chạy mười tám. Cả hai số cậu đều nhận. Còn mười hai thì cậu bỏ qua.

Một vận tốc có thể đi từ năm đến mười tám mà dọc đường không có lúc nào bằng mười hai không?

![Hình 1. Ở cối xay là năm, trên cầu là mười tám. Giữa hai chỗ ấy là tấm biển.](figs/01-vi.svg)

## Như một ngọn đèn

Oliver có sẵn một ví dụ. Đèn đang tắt, rồi đèn sáng. Ở giữa chẳng có gì, không có một phần tư ánh sáng cũng không có một nửa. Vận tốc sao lại không thể như thế? Con ngựa nhỏ đã nhảy vọt một cái, cậu nói, và cú nhảy ấy đưa vận tốc từ năm lên mười tám.

Alice lắc đầu. Xe trượt không thể đi từ cối xay đến cầu mà không ngang qua tấm biển, vì vị trí của xe thay đổi không có chỗ nhảy. Đó là định lý giá trị trung gian: hàm số liên tục không bỏ sót số nào nằm giữa hai giá trị của hàm. Vậy vận tốc cũng không bỏ sót số mười hai được.

"Vận tốc có liên tục không?" bà thẩm phán hỏi. "Ai hứa với cháu điều đó?"

Alice lật vở tìm. Chỗ nào quãng đường có vận tốc thì ở đó quãng đường liên tục. Cô chỉ tìm được có thế. Về bản thân vận tốc thì không có chữ nào. Vậy lý do của cô chưa đứng vững, và bà thẩm phán đi tìm một lý do khác.

## Chiếc xe chỉ biết chạy mười hai

Không ai thấy Oliver chạy mười hai, thế thì bà thẩm phán nghĩ ra một người chẳng làm gì khác ngoài việc chạy mười hai. Một chiếc xe trượt thứ hai qua cối xay cùng lúc với cậu, và suốt đường xe ấy chạy đúng mười hai kilômét một giờ. Giờ hãy nhìn độ chênh giữa hai xe. Nếu Oliver nhanh dần đều thì cậu ở trước xe kia chừng này mét. Dấu trừ nghĩa là ở phía sau.

| Phút | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Vận tốc của Oliver (km/h) | 5 | 7,2 | 9,3 | 11,5 | 13,7 | 15,8 | 18 |
| Ở trước xe kia (mét) | 0 | −98,6 | −161,1 | −187,5 | −177,8 | −131,9 | −50 |

![Hình 2. Ở trên là vận tốc của Oliver. Ở dưới là độ chênh so với chiếc xe chạy mười hai. Độ chênh thấp nhất đúng vào lúc chính Oliver chạy mười hai.](figs/02-vi.svg)

Có thể cậu chẳng hề nhanh dần đều. Không sao, vì bà thẩm phán chỉ cần hai đầu. Ở cối xay cậu chạy năm, xe kia chạy mười hai. Vậy cậu đang tụt lại, và chỉ một thoáng sau cối xay độ chênh đã thấp hơn lúc ở cối xay. Trên cầu cậu chạy mười tám, xe kia chạy mười hai. Vậy cậu đang đuổi theo, và một thoáng trước khi tới cầu độ chênh còn thấp hơn lúc ở trên cầu.

Độ chênh thay đổi không có chỗ nhảy, nên trong sáu phút ấy có một lúc độ chênh đạt giá trị thấp nhất. (Đây là định lý giá trị lớn nhất và nhỏ nhất ở Chương 6. Ở đây ta cũng tạm tin.) Giá trị thấp nhất không nằm ở lúc đầu, cũng không nằm ở lúc cuối. Vậy lúc ấy nằm ở giữa, là một thời điểm bên trong. Mà tại chỗ thấp nhất bên trong thì hệ số góc bằng $0$. Đó là quy tắc Fermat, trong truyện đầu tiên của chương. Tại thời điểm ấy độ chênh không tăng cũng không giảm, tức là hai xe có cùng vận tốc. Xe kia chạy mười hai. Vậy Oliver cũng chạy mười hai.

Viết bằng chữ: $f(t)$ là quãng đường, $f'(t)$ là vận tốc, và $k$ là một số nằm giữa $f'(a)$ và $f'(b)$. Độ chênh là

$$g(t)=f(t)-k\,t,\qquad g'(t)=f'(t)-k.$$

Ở một đầu $g'$ âm, ở đầu kia $g'$ dương. Vậy $g$ có giá trị thấp nhất ở bên trong, hoặc giá trị cao nhất ở bên trong nếu đầu nhanh đến trước, và tại đó $f'(c)=k$. Đây là **định lý Darboux**: nếu hàm số có đạo hàm tại mỗi chỗ từ $a$ đến $b$ thì đạo hàm nhận mọi giá trị nằm giữa $f'(a)$ và $f'(b)$. Với Oliver đó là $7$, là $12$, là $17{,}9$ và tất cả các số khác ở giữa. Về số $20$ thì định lý im lặng. Định lý cũng không nói chỗ ấy ở đâu, hay có mấy chỗ như thế.

::: {.verse}
**Bên chiếc xe chạy đều**

| Chạy năm thì tụt lại,
| Xe kia cứ mười hai.
| Mười tám thì đuổi tới,
| Khoảng cách hết kéo dài.
|
| Có lúc tụt xa nhất,
| Độ chênh bỗng đứng yên.
| Hai xe nhanh như một:
| Đúng mười hai. Đưa tiền.
:::

Còn cú nhảy của con ngựa? Giả sử vận tốc thật sự đi từ năm lên mười tám trong đúng một thời điểm. Khi ấy đồ thị quãng đường bị gãy góc ở đó, bên trái có độ dốc của số năm, bên phải có độ dốc của số mười tám, mà chỗ gãy góc thì không có hệ số góc nào cả. Định lý đòi hỏi mỗi thời điểm phải có một vận tốc. "Vậy là tại thời điểm ấy cháu không có vận tốc," bà thẩm phán nói. "Không phải năm, không phải mười tám, cũng không phải không. Cháu có muốn khai trước tòa như thế không?" Oliver ngẫm nghĩ rồi rút lại cú nhảy.

![Hình 3. Vận tốc mà nhảy thì đồ thị quãng đường phải gãy góc. Tại chỗ gãy góc không có vận tốc.](figs/03-vi.svg)

## Cái kim không chịu đứng yên

Có đáng phải mất công thế không? Vận tốc thật thì chắc là thay đổi từ từ chứ. Alice muốn thấy một vận tốc không như thế, và quả có thật. Lấy quãng đường $k(x)=x^2\sin\frac1x$, với $k(0)=0$. Sin lên xuống giữa $-1$ và $1$, và $x$ càng gần $0$ thì lên xuống càng nhanh. Thừa số $x^2$ ép các con sóng ấy bẹp xuống, vì $k$ luôn nằm giữa $-x^2$ và $x^2$. Thành ra ngay cả tại $0$ cũng có hệ số góc: dây cung từ $0$ đến $x$ có hệ số góc $\frac{k(x)}x=x\sin\frac1x$, độ lớn nhiều nhất là $|x|$, và số này dần đến $0$. Vậy $k'(0)=0$.

Ở mọi chỗ khác, các quy tắc của Chương 7 cho $k'(x)=2x\sin\frac1x-\cos\frac1x$. (Đạo hàm của sin là cosin, đạo hàm của cosin là trừ sin: điều này ta tạm tin cho đến Chương 16.) Hãy xem vài chỗ gần $0$.

| $x$ | $\frac1{20\pi}\approx0{,}01592$ | $\frac1{21\pi}\approx0{,}01516$ | $\frac1{200\pi}\approx0{,}00159$ | $\frac1{201\pi}\approx0{,}00158$ | $0$ |
|---|---:|---:|---:|---:|---:|
| Hệ số góc $k'(x)$ | −1 | 1 | −1 | 1 | 0 |

Tại bốn chỗ đầu, sin bằng $0$ còn cosin bằng $1$ hoặc $-1$. Dù đứng ở đâu, từ đó đến $0$ vẫn còn những chỗ như vậy nữa. Thế nên gần $0$ hệ số góc cứ đu từ $-1$ sang $1$ rồi quay lại, hết lần này đến lần khác, và không có giới hạn tại đó. Đây là một đạo hàm có mặt ở khắp nơi mà không liên tục. Gặp hàm này thì lý do ngắn gọn của Alice hỏng. Lý do của bà thẩm phán vẫn đứng vững, vì chỉ cần có vận tốc, còn vận tốc có ngoan hay không thì mặc. Vậy cả hệ số góc này cũng nhận mọi giá trị giữa $-1$ và $1$, và nhận đủ trong mỗi mẩu sát $0$, dù mẩu ấy ngắn đến đâu.

![Hình 4. Bên trái là quãng đường, bị ép giữa hai parabol. Bên phải là hệ số góc, cứ đu mãi giữa khoảng −1 và 1.](figs/04-vi.svg)

## Hai đoạn đường ray

Một thanh ray đi theo $x^2$ cho đến $x=1$, từ đó trở đi đi theo $2x-1$. Hai công thức, Oliver nói, vậy chỗ nối phải gãy góc. Bà thẩm phán đưa cậu một cái bảng để điền, có thêm hai mối nối nữa.

| Đến 1, rồi từ 1 | Độ cao ở chỗ nối | Hệ số góc gần chỗ nối | Hệ số góc tại chỗ nối |
|---|---|---|---|
| $x^2$, rồi $2x-1$ | 1 và 1 | dần đến 2 và 2 | 2 |
| $x^2$, rồi $2x$ | 1 và 2 | dần đến 2 và 2 | không có, vì có bậc |
| $x^2$, rồi $x$ | 1 và 1 | dần đến 2 và 1 | không có, vì gãy góc |

![Hình 5. Ba mối nối tại chỗ 1. Chỉ ở mối thứ nhất cả độ cao lẫn hệ số góc đều khớp.](figs/05-vi.svg)

Ở dòng đầu không ai phải tính tỉ số ngay tại chỗ nối. Sao lại được phép thế? Lấy một đoạn ngắn từ $1$ đến $1+h$. Theo định lý giá trị trung bình, dây cung của đoạn ấy có hệ số góc $f'(c)$ với một $c$ nào đó nằm giữa $1$ và $1+h$. Khi $h$ nhỏ dần thì $c$ bị dồn về phía $1$, muốn hay không cũng vậy. Ở đó mọi hệ số góc đều gần $2$, nên hệ số góc của dây cung cũng gần $2$. Mà giới hạn của các dây cung chính là đạo hàm tại $1$. **Nếu hàm số liên tục tại một chỗ và khi ta lại gần chỗ ấy hệ số góc có giới hạn, thì giới hạn này là đạo hàm tại chính chỗ ấy.** Dòng thứ hai cho thấy chữ "liên tục" dùng để làm gì. Dây cung xuất phát từ chỗ nối đi sang phải thì phải trèo qua cái bậc, dù đoạn ấy ngắn đến đâu. Hệ số góc của dây cung chẳng hề gần $2$, và ở đó định lý giá trị trung bình không dùng được.

Nếu chỉ lại gần từ bên phải thì ta được hệ số góc bên phải, và từ bên trái cũng tương tự.

## Không ngọn đèn nào là vận tốc

Giờ quay lại ngọn đèn. Viết $0$ cho lúc tắt, $1$ cho lúc sáng: tại mỗi thời điểm trước mười hai giờ trưa là $0$, từ mười hai giờ trưa trở đi là $1$. Có quãng đường nào nhận đúng hàm này làm vận tốc không? Theo định lý Darboux thì vận tốc ấy phải có lúc bằng $\frac12$, mà chẳng có lúc nào như thế. Vậy là không có.

Nhờ hai đoạn ray ta còn thấy được nhiều hơn. Giả sử tại mỗi thời điểm đều có vận tốc, và khi ta tiến đến một thời điểm từ bên phải thì vận tốc có giới hạn. Khi ấy giới hạn này chính là vận tốc tại thời điểm đó. Từ bên trái cũng thế. Vậy đạo hàm không có chỗ nhảy. Nếu ở đâu đó đạo hàm không liên tục thì ít nhất ở một bên không có giới hạn, như cái kim ở gần $0$.

Điều này không chỉ để thu tiền. Một lối đi mở đầu với hệ số góc $-1$ và kết thúc với hệ số góc $3$ thì ở giữa có một chỗ nằm ngang, cho dù chẳng ai biết công thức. Còn một bảng vận tốc ghi năm rồi ghi mười tám thì hoặc là đã có một cú va, hoặc là xe đã chạy qua hết các số ở giữa mà không ai ghi lại.

![Hình 6. Lúc đầu đi xuống, lúc cuối đi lên. Ở giữa có một chỗ mà hòn bi có thể nằm yên.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ ngọn đèn đến đạo hàm không biết nhảy.](figs/07-vi.svg)

Vậy là một đồng curon cho đoạn từ cối xay đến cầu. Oliver đặt đồng tiền lên bàn. Nhưng trước cửa tòa cháu đã dừng xe, bà thẩm phán nói, mà từ mười tám xuống không thì lại qua mười hai một lần nữa. Cậu đặt thêm đồng thứ hai. Đến lượt bà lặng thinh. Sáng nay chính bà cũng đi xe trượt đến tòa, gần như suốt đường chạy mười bốn. Bà đặt hai đồng curon của mình cạnh hai đồng của cậu, rồi mới gạch bỏ điều luật. Đúng theo thứ tự ấy.

::: {.verse}
**Qua trạm mười hai**

| Kim kia cứ việc rung hoài,
| Rung sao cũng chẳng bỏ ngoài số chi.
| Đang năm mà muốn lên thì
| Qua từng số giữa, có gì lạ đâu.
| Bật đèn thì nhảy được mau,
| Xe thì từng số, trước sau trả tiền.
| Mười hai đứng giữa hai bên,
| Ai đi ngang đó chớ quên một đồng.
:::

Ngoài kia hai chiếc xe trượt chạy ngang nhau qua trạm, cuộc đua tính từ chỗ ấy. Có người chụp một tấm ảnh đúng vào thời điểm này. Trong ảnh cả hai xe đều đi được không mét trong không giây. Từ thời điểm đầu tiên ấy có biết được xe nào nhanh hơn, và nhanh gấp mấy lần không?

## Bí mật toán học

> **Định lý Darboux.** Cho $f$ khả vi trên $[a;b]$, tại $a$ và $b$ lấy đạo hàm một phía, và cho $k$ nằm hẳn giữa $f'(a)$ và $f'(b)$. Khi đó có một $c$ thuộc $(a;b)$ với $f'(c)=k$.
>
> **Giới hạn của đạo hàm.** Cho $f$ liên tục tại $c$ và trên một đoạn ngắn bên phải $c$, khả vi trên đoạn ngắn ấy trừ điểm $c$. Nếu $f'(x)\to L$ khi $x\to c^+$ thì đạo hàm bên phải của $f$ tại $c$ là $L$. Từ bên trái cũng vậy.
>
> **Không có chỗ nhảy.** Cho $f$ khả vi trên một khoảng mở chứa $c$. Nếu $f'$ có giới hạn một phía tại $c$ thì giới hạn này bằng $f'(c)$.

Ký hiệu $x\to c^+$ nghĩa là $x$ tiến đến $c$ từ bên phải, qua những số lớn hơn $c$. Đạo hàm một phía là giới hạn hệ số góc của những dây cung chỉ nằm về một phía.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Định lý Darboux | Đồng curon cho số mười hai | Biết một hệ số góc đã xảy ra dù không ai thấy |
| Trừ đi xe chạy đều, tìm chỗ chênh thấp nhất | Chiếc xe chỉ biết chạy mười hai | Chứng minh mà không cần vận tốc liên tục |
| Đạo hàm có thể rung | Cái kim ở gần $0$ | Hiểu vì sao chứng minh không ngắn hơn được |
| Giới hạn của hệ số góc là hệ số góc | Hai đoạn đường ray | Tìm đạo hàm ở chỗ nối |
| Hàm có bậc không là đạo hàm | Ngọn đèn | Nhận ra những hàm số không là vận tốc của ai |

## Thử nghĩ xem

1. Một ô tô đang đứng yên, lúc sau chạy $50$, rồi lại đứng yên. Ít nhất có mấy lần xe chạy đúng $30$?
2. Hệ số góc của $f$ tại $0$ là $-1$, tại $2$ là $3$, và ở giữa chỗ nào $f$ cũng có hệ số góc. Hãy chứng tỏ $f$ có một điểm dừng giữa $0$ và $2$. Điểm ấy có chắc là cực tiểu địa phương không?
3. Với $f(x)=|x|^3$, hệ số góc bên phải $0$ là $3x^2$, bên trái $0$ là $-3x^2$. Hãy tìm $f'(0)$ mà không tính tỉ số.

::: {.answers}
**Lời giải.** 1. Ít nhất hai lần, một lần trên đường từ $0$ lên $50$ và một lần khi xuống. 2. Số $0$ nằm giữa $-1$ và $3$, nên $f'(c)=0$ với một $c$ ở giữa. Không phải điểm nào như thế cũng là cực tiểu địa phương. Nhưng chỗ thấp nhất trên $[0;2]$ không nằm ở hai đầu, giống như trong truyện, nên ít nhất một trong các điểm dừng ấy là cực tiểu địa phương. 3. $f$ liên tục tại $0$, và khi $x$ dần đến $0$ thì cả hai hệ số góc đều dần đến $0$. Vậy $f'(0)=0$.
:::

## Ghi chú lịch sử

**Cái kim nhảy thật.** Ngày 14 tháng 10 năm 1947, Chuck Yeager thực hiện chuyến bay có người lái nhanh hơn âm thanh lần đầu tiên. Ngay trước đó, ở khoảng $0{,}98$ lần vận tốc âm thanh, cái kim của đồng hồ đo tỉ số này rung lên, rồi nhảy vọt ra ngoài thang đo. Máy bay đạt khoảng $1{,}06$ lần vận tốc âm thanh, ở độ cao chừng 13 000 mét. Vận tốc của máy bay có nhảy không? Nhà sử học Richard Hallion giải thích rằng cú nhảy của kim là do sóng xung kích lúc ấy vừa lướt qua mũi máy bay. Cái kim bị không khí làm nhiễu. Còn chính chiếc máy bay thì đi qua từng số ở giữa.

*Nguồn: R. P. Hallion, "On the Frontier", NASA SP-4303.*
